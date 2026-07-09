from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path("",views.home,name="home"),
    path('login_user/', views.login_user, name='login_user'),
    path('logout_user/', views.logout_user, name='logout_user'),
    path('register_user/', views.register_user, name='register_user'),
    path('change_password/', views.change_password, name='change_password'),
    path('reset-password/', views.custom_password_reset_request, name='password_reset'),
    path('reset/<uidb64>/<token>/', views.custom_password_reset_confirm, name='custom_password_reset_confirm'),
    path("teacher-request/<int:user_id>/", views.teacher_request_detail, name="teacher_request_detail"),
    path("teacher-request/<int:user_id>/approve/", views.approve_teacher, name="approve_teacher"),
    path("teacher-request/<int:user_id>/reject/", views.reject_teacher, name="reject_teacher"),
]