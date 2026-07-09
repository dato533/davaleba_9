from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm, PasswordResetForm, SetPasswordForm
from django.contrib.auth.models import AbstractUser
from .forms import CustomUserRegisterForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from .tasks import send_welcome_email, send_teacher_request_email, send_password_reset_email
from .models import CustomUser


def home(request):
    return render(request,"users/home.html")


def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.role=="teacher":
                if user.is_teacher_approved:
                    return redirect("Django:teacher_dashboard")
                else:
                    logout(request)
                    messages.error(request,"Your teacher account is not approved yet.")
                    return redirect("users:login_user")
            else:
                return redirect("Django:student_dashboard")
        else:
            messages.error(request, 'invalig username or password')
    else:
        form = AuthenticationForm()
    
    return render(request, 'users/login_user.html', {'form':form})


def logout_user(request):
    logout(request)
    return redirect('users:home')


def register_user(request):
    if request.method == 'POST':
        form = CustomUserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            if user.role == 'teacher':
                user.is_teacher_approved = False
                user.save()
                domain=get_current_site(request).domain
                admin_link=reverse("users:teacher_request_detail",kwargs={"user_id":user.id})
                full_url=f"http://{domain}{admin_link}"
                send_mail(
                        subject="New teacher registration request",
                        message=f"""
                    New teacher wants to register.

                    Username: {user.username}
                    Email: {user.email}

                    Open this link:
                    {full_url}
                    """,
                        from_email="admin@django.com",
                        recipient_list=["admin@gmail.com"],
                        fail_silently=False,
                    )
                messages.success(request, 'Your teacher request was sent to admin.')
                return redirect('users:login_user')
            else:
                send_mail(
                        subject="welcome!!!",
                        message="Thanks for signing up!",
                        from_email="admin@django.com",
                        recipient_list=[user.email],
                        fail_silently=False,
                    )
                login(request, user)
                messages.success(request, 'You are logged in')
                return redirect("Django:student_dashboard")
    else:
        form = CustomUserRegisterForm()
    return render(request, 'users/register_user.html', {'form': form})


@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password change sucsessfull.')
            return redirect('Django:student_dashboard')
        else:
            messages.error(request, 'Incorrect. Try again.')
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, 'users/change_password.html', {'form':form})


def custom_password_reset_request(request):
    if request.method == 'POST':
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            user_email = form.cleaned_data['email']
            users = form.get_users(user_email)
            for user in users:
                token = default_token_generator.make_token(user)
                uid = urlsafe_base64_encode(force_bytes(user.pk))
                domain = get_current_site(request).domain
                reset_link = reverse('users:custom_password_reset_confirm', kwargs={'uidb64':uid, 'token':token})
                full_url = f'http://{domain}{reset_link}'
                message = render_to_string('users/password_reset_email.html',{'user':user, 'reset_url':full_url})
                send_mail(
                        subject="Reset your password",
                        message=message,
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[user.email],
                        fail_silently=False,
                    )
            messages.success(request, 'We habe sent you an email wit a link to reset your password.')
            
            return redirect('users:login_user')
    else:
        form = PasswordResetForm()

    return render(request, 'users/password_reset.html', {'form':form})


def custom_password_reset_confirm(request, uidb64, token):
    from users.models import CustomUser
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = get_object_or_404(CustomUser, pk=uid)
    except (TypeError, ValueError, OverflowError, CustomUser.DoesNotExist):
        user=None

    if user is not None and default_token_generator.check_token(user, token):
        if request.method == 'POST':
            form = SetPasswordForm(user, request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Your password was reseted.')
                return redirect('users:login_user')
        else:
            form = SetPasswordForm(user)
        return render(request, 'users/password_reset_confirm.html', {'form':form})
    else:
        messages.error(request, 'The reset link is invalid or has expired.')
        return redirect('users:password_reset')
    

@login_required(login_url="/admin/login/")
@user_passes_test(lambda user:user.is_superuser,login_url="/admin/login/")
def teacher_request_detail(request,user_id):
    teacher=get_object_or_404(CustomUser,id=user_id,role="teacher")
    return render(request,"users/teacher_request_detail.html",{"teacher":teacher})


@login_required(login_url="/admin/login/")
@user_passes_test(lambda user:user.is_superuser,login_url="/admin/login/")
def approve_teacher(request,user_id):
    teacher=get_object_or_404(CustomUser,id=user_id,role="teacher")
    teacher.is_teacher_approved=True
    teacher.save()
    messages.success(request,"Teacher approved.")
    return redirect("admin:index")


@login_required(login_url="/admin/login/")
@user_passes_test(lambda user:user.is_superuser,login_url="/admin/login/")
def reject_teacher(request,user_id):
    teacher=get_object_or_404(CustomUser,id=user_id,role="teacher")
    teacher.delete()
    messages.success(request,"Teacher rejected and deleted.")
    return redirect("admin:index")


