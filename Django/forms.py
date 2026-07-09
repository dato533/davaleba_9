from django import forms
from .models import Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields=["title",
                "hours",
                "start_date"
                ]
        widgets={
            "start_date":forms.DateInput(attrs={"type":"date"}),
        }