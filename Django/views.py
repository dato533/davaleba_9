from django.shortcuts import render,redirect,get_object_or_404
from .forms import CourseForm
from .models import Course
from django.contrib.auth.decorators import login_required


@login_required
def course_list(request):
    if request.user.role=="teacher":
        courses=Course.objects.filter(teacher=request.user)
    else:
        courses=Course.objects.all()

    form=None

    if request.user.role=="teacher" and request.user.is_teacher_approved:
        if request.method=="POST":
            form=CourseForm(request.POST)
            if form.is_valid():
                course=form.save(commit=False)
                course.teacher=request.user
                course.save()
                return redirect("Django:course_list")
        else:
            form=CourseForm()

    return render(request,"course_list.html",{"form":form,"courses":courses})


@login_required
def register_course(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    if request.user.role=="student":
        course.students.add(request.user)
    return redirect("Django:student_dashboard")


@login_required
def unregister_course(request,course_id):
    course=get_object_or_404(Course,id=course_id)
    if request.user.role=="student":
        course.students.remove(request.user)
    return redirect("Django:student_dashboard")


@login_required
def edit_course(request,id):
    course=get_object_or_404(Course,id=id,teacher=request.user)

    if request.user.role!="teacher" or not request.user.is_teacher_approved:
        return redirect("Django:course_list")

    if request.method=="POST":
        form=CourseForm(request.POST,instance=course)
        if form.is_valid():
            form.save()
            return redirect("Django:course_list")
    else:
        form=CourseForm(instance=course)

    return render(request,"edit_course.html",{"form":form})


@login_required
def delete_course(request,id):
    course=get_object_or_404(Course,id=id,teacher=request.user)

    if request.user.role=="teacher" and request.user.is_teacher_approved:
        course.delete()

    return redirect("Django:course_list")


@login_required
def student_dashboard(request):
    courses=request.user.courses.all()
    return render(request,"students/student_dashboard.html",{"courses":courses})


@login_required
def teacher_dashboard(request):
    if request.user.role!="teacher" or not request.user.is_teacher_approved:
        return redirect("Django:student_dashboard")

    courses=Course.objects.filter(teacher=request.user)
    return render(request,"teachers/teacher_dashboard.html",{"courses":courses})


@login_required
def course_students(request,id):
    course=get_object_or_404(Course,id=id,teacher=request.user)
    students=course.students.all()
    return render(request,"students/course_students.html",{"course":course,"students":students})