from django.urls import path
from . import views

app_name="Django"

urlpatterns=[
    path("student/", views.student_dashboard, name="student_dashboard"),
    path("teacher/", views.teacher_dashboard, name="teacher_dashboard"),
    path("courses/", views.course_list, name="course_list"),
    path("courses/edit/<int:id>/", views.edit_course, name="edit_course"),
    path("courses/delete/<int:id>/", views.delete_course, name="delete_course"),
    path("courses/students/<int:id>/", views.course_students, name="course_students"),
    path("course/<int:course_id>/register/", views.register_course, name="register_course"),
    path("course/<int:course_id>/unregister/", views.unregister_course, name="unregister_course"),
]