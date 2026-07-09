from .models import CustomUser
from django.dispatch import receiver
from django.db.models.signals import post_save, post_delete
from django.core.mail import send_mail
import os


# @receiver(post_save, sender=CustomUser, dispatch_uid='send_welcome_email')
# def send_welcome_email(sender, instance, created, **kwargs):
#     if created:
#         send_mail(
#             'welcome!!!',
#             'Thanks for signing up!',
#             'admin@django.com',
#             [instance.email],
#             fail_silently=False,
#         )