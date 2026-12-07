from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="students_list", permanent=False), name="home"),
    path("students/list/", views.students_list, name="students_list"),
    path("students/create/", views.student_create, name="student_create"),
    path("students/update/<int:pk>/", views.student_update, name="student_update"),
    path("students/delete/<int:pk>/", views.student_delete, name="student_delete"),

    path("teachers/list/", views.teachers_list, name="teachers_list"),
    path("teachers/create/", views.teacher_create, name="teacher_create"),
    path("teachers/update/<int:pk>/", views.teacher_update, name="teacher_update"),
    path("teachers/delete/<int:pk>/", views.teacher_delete, name="teacher_delete"),
]
