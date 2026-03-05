from django.shortcuts import render, get_object_or_404, redirect
from .models import Professor, Course, Student, Enrollment

# Create your views here.


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    enrollments = Enrollment.objects.filter(course=course)
    return render(request, 'course_detail.html', {'course': course, 'enrollments': enrollments})

def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    enrollments = Enrollment.objects.filter(student=student)
    return render(request, 'student_detail.html', {'student': student, 'enrollments': enrollments})