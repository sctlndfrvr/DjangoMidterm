from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from .models import Professor, Course, Student, Enrollment
from django.http import HttpResponse
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.core.mail import send_mail
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

# Create your views here.


def course_list(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})

def student_list(request):
    search_query = request.GET.get('q', '')
    sort_by = request.GET.get('sort', 'name')
    students = Student.objects.all().order_by(sort_by)
    if search_query:
        students = students.filter(name__icontains=search_query)
    paginator = Paginator(students, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'student_list.html', {'page_obj': page_obj, 'sort_by': sort_by, 'search_query': search_query})


@login_required
def student_list(request):
    search_query = request.GET.get('q', '')
    sort_by = request.GET.get('sort', 'name')
    students = Student.objects.all().order_by(sort_by)

    if search_query:
        students = students.filter(name__icontains=search_query)

    paginator = Paginator(students, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'student_list.html', {
        'page_obj': page_obj,
        'sort_by': sort_by,
        'search_query': search_query
    })

def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    enrollments = Enrollment.objects.filter(course=course)
    return render(request, 'course_detail.html', {'course': course, 'enrollments': enrollments})

def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    enrollments = Enrollment.objects.filter(student=student)
    return render(request, 'student_detail.html', {'student': student, 'enrollments': enrollments})

def test_mail(request):
    send_mail("Email", "Hello, World", "admin@university.com", ["student@test.com"], fail_silently=False)
    return HttpResponse("Test Mail")

def student_create(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        enrollment_year = request.POST.get('enrollment_year')
        major = request.POST.get('major')
        photo = request.FILES.get('photo')

        Student.objects.create(
            name=name, email=email,
            enrollment_year=enrollment_year,
            major=major, photo=photo
        )
        return redirect('student_list')

    return render(request, 'student_form.html')


def student_delete(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        student.delete()
        return redirect('student_list')
    return render(request, 'student_confirm_delete.html', {'student': student})


def dashboard(request):
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_professors = Professor.objects.count()

    # Передаем эти цифры в HTML-шаблон
    return render(request, 'dashboard.html', {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_professors': total_professors,
    })


from django.http import JsonResponse


def student_api_list(request):
    search_query = request.GET.get('q', '')
    students = Student.objects.all()

    if search_query:
        students = students.filter(name__icontains=search_query)

    data = []
    for student in students:
        data.append({
            'id': student.id,
            'name': student.name,
            'email': student.email,
            'major': student.major,
            'enrollment_year': student.enrollment_year
        })

    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})