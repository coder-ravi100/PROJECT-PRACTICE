from django.shortcuts import render,redirect
from django.contrib import messages
from .models import Student,Course
# Create your views here.

def insert_student(request):
    if request.method == "POST":
        name =  request.POST["name"]
        course_ids = request.POST.getlist('course')

        student = Student.objects.create(name=name)
        student.course.set(course_ids) #ManyToMany Save

        return redirect('student-list')
    courses = Course.objects.all()
    context = {
        'courses' : courses
    }
    return render(request,'student_insert.html',context)


def students_list(request):
    courses = Course.objects.all()
    std = Student.objects.all()

    context = {
        'courses' :courses,
        'std' : std
    }
    return render(request,'student_list.html',context)

def edit_student(request):
    return render(request,'student_edit.html')

def delete_student(request):
    return render(request,'student_delete.html')

def course(request):
    if request.method == "POST":
        title = request.POST["title"]

        Course.objects.create(title=title)
        return redirect('students-list')
        
    return render(request,'course.html')


def course_list(request):
    courses = Course.objects.all()
    context = {
        'courses' : courses
    }
    return render(request,'course_list.html',context)


def course_edit(request):
    return render(request,'course_edit.html')


def course_delete(request):
    return render(request,'course_delete.html')