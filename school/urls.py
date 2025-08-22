from django.urls import path
from . import views

urlpatterns = [
    # Home -> students list
    path('', views.student_list, name='student_list'),

    # Students
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/new/', views.student_create, name='student_create'),
    path('students/<int:pk>/edit/', views.student_update, name='student_update'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),
    path('students/<int:pk>/enrollments/', views.manage_enrollment, name='manage_enrollment'),
    path('students/<int:student_pk>/enroll/<int:course_pk>/', views.enroll_student_in_course, name='enroll_student_in_course'),
    path('students/<int:student_pk>/unenroll/<int:course_pk>/', views.unenroll_student_from_course, name='unenroll_student_from_course'),

    # Courses
    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:pk>/', views.course_detail, name='course_detail'),
    path('courses/new/', views.course_create, name='course_create'),
    path('courses/<int:pk>/edit/', views.course_update, name='course_update'),
    path('courses/<int:pk>/delete/', views.course_delete, name='course_delete'),

    # Reports
    path('reports/overview/', views.reports_overview, name='reports_overview'),
]
