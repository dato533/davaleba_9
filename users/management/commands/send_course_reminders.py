from django.core.management.base import BaseCommand
from django.core.mail import send_mail
from django.utils import timezone
from Django.models import Course

class Command(BaseCommand):
    help="Send course reminders"

    def handle(self,*args,**kwargs):
        tomorrow=timezone.now().date()+timezone.timedelta(days=1)
        courses=Course.objects.filter(start_date=tomorrow)

        for course in courses:
            for student in course.students.all():
                send_mail(
                    subject="Course starts tomorrow!",
                    message=f"""
Hello {student.username}!

Tomorrow starts your course:
{course.title}

Teacher: {course.teacher.username}

Good luck!
""",
                    from_email="admin@django.com",
                    recipient_list=[student.email],
                    fail_silently=False,
                )

        self.stdout.write(self.style.SUCCESS("Course reminders sent."))