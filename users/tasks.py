from celery import shared_task
from django.core.mail import send_mail


@shared_task
def  send_welcome_email(user_email):
    send_mail(
        subject='welcome!!!',
        message='Thanks for signing up!',
        from_email='admin@django.com',
        recipient_list=[user_email],
        fail_silently=False,
    )


@shared_task
def send_teacher_request_email(username,email,link):
    send_mail(
        subject="New teacher registration request",
        message=f"""
New teacher wants to register.

Username: {username}

Email: {email}

Open this link:
{link}
""",
        from_email="admin@django.com",
        recipient_list=["admin@gmail.com"],
        fail_silently=False,
    )


@shared_task
def send_password_reset_email(user_email,message):
    send_mail(
        subject="Reset your password",
        message=message,
        from_email="webmaster@example.com",
        recipient_list=[user_email],
        fail_silently=False,
    )