from django.urls import path
from . import views 

urlpatterns = [
    path('students/', views.insert_student, name='insert-student'),
    path('students_list/', views.students_list, name='student-list'),

    path('course/', views.course, name='course'),
    path('course_list/', views.course_list, name='course-list'),
]
