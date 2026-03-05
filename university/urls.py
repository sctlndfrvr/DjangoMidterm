from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.course_list, name='course_list'),
    path('students/', views.student_list, name='student_list'),
    path('courses/<int:course_id>/', views.course_detail, name='course_detail'),
    path('students/<int:student_id>/', views.student_detail, name='student_detail'),
]