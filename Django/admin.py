from django.contrib import admin
from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display=("title","teacher","hours","start_date")
    list_filter=("teacher","start_date")
    search_fields=("title","teacher__username")
