from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm, PasswordResetForm, SetPasswordForm
from django.contrib.auth.models import AbstractUser
from .forms import CustomUserRegisterForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.tokens import default_token_generator
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse

def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('Django:student_list')
        else:
            messages.error(request, 'invalig username or password')
    else:
        form = AuthenticationForm()
    
    return render(request, 'users/login_user.html', {'form':form})


def logout_user(request):
    logout(request)
    return redirect('users:login_user')


def register_user(request):
    if request.method == 'POST':
        form = CustomUserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            
            raw_password = form.cleaned_data['password1']
            username = form.cleaned_data['username']
            user = authenticate(request, username=username, password=raw_password)
            if user is not None:
                login(request, user)
                messages.success(request, 'you are logged in')
                return redirect('Django:student_list')
    else:
        form = CustomUserRegisterForm()
        
    return render(request, 'users/register_user.html', {'form':form})


@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password change sucsessfull.')
            return redirect('Django:student_list')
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
                send_mail(subject='Reset your password', message=message, from_email=settings.DEFAULT_FROM_EMAIL, recipient_list=[user.email])
            messages.success(request, 'We habe sent you an email wit a link to reset your password.')
            
            return redirect('Django:student_list')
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


