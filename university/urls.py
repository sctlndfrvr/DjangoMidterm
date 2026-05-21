from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('courses/', views.course_list, name='course_list'),
    path('students/', views.student_list, name='student_list'),
    path('courses/<int:course_id>/', views.course_detail, name='course_detail'),
    path('students/<int:student_id>/', views.student_detail, name='student_detail'),
    path('send-email/', views.test_mail, name='test_mail'),
    path('students/create/', views.student_create, name='student_create'),
    path('students/<int:student_id>/delete/', views.student_delete, name='student_delete'),
    path('api/students/', views.student_api_list, name='student_api_list'),
]