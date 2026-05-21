from django.contrib import admin, messages
from django.core.mail import send_mail
from .models import Professor, Course, Student, Enrollment

class EnrollmentInLine(admin.TabularInline):
    model = Enrollment
    extra = 1

@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'department')
    search_fields = ('name', 'email',)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'code', 'professor', 'credits', 'semester')
    list_filter  = ('professor', 'semester')
    search_fields = ('title', 'code')

@admin.action(description='Send Email')
def send_email(modeladmin, request, queryset):
    for student in queryset:
        send_mail('Test Mail', 'Hello, World!', 'admin@university.com', [student.email], fail_silently=False)
    messages.success(request, 'Email sent successfully')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'major', 'enrollment_year')
    search_fields = ('name', 'email',)
    inlines = [EnrollmentInLine]
    actions = [send_email]

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'grade')
    list_filter = ('course', 'grade')

