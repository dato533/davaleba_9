from django.db import models
from django.contrib.auth.models import AbstractUser



class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    role_choices = (('teacher', 'Teacher'),('student', 'Student'),)

    role = models.CharField(max_length=20,choices=role_choices,default='student')
    is_teacher_approved = models.BooleanField(default=False)
    
    def __str__(self):
        return self.username
