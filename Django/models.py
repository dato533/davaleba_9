from django.db import models
from django.conf import settings

class Course(models.Model):
    title=models.CharField(max_length=100)
    teacher=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="teacher_courses")
    hours=models.IntegerField()
    start_date=models.DateField(verbose_name="Course start date")
    students=models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name="courses")

    def __str__(self):
        return self.title