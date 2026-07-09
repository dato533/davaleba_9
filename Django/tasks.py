from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone
from .models import Course


@shared_task
def send_course_reminders():
    tomorrow = timezone.now().date() + timezone.timedelta(days=1)
    courses = Course.objects.filter(start_date=tomorrow)
    for course in courses:
        for student in course.students.all():
            send_mail(
                subject='Course starts tomorrow!',
                message=f'''
                Hello {student.name}!
                Tomorrow starts your course:
                {course.title}
                Teacher: {course.teacher.username}
                Good luck!
                ''',
                from_email='admin@django.com',
                recipient_list=[student.email],
                fail_silently=False,
            )