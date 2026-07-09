import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE","Django_Forms.settings")

app=Celery("Django_Forms")
app.config_from_object("django.conf:settings",namespace="CELERY")
app.autodiscover_tasks()