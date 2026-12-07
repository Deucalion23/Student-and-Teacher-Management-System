from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Student, Teacher
from .forms import StudentForm, TeacherForm


def students_list(request):
    limit = request.GET.get('limit', 'all')
    query = request.GET.get('q', '').strip()

    queryset = Student.objects.all().order_by('student_id')
    if query:
        queryset = queryset.filter(
            Q(name__icontains=query) |
            Q(student_id__icontains=query) |
            Q(course__icontains=query)
        )

    if limit == 'first10':
        queryset = queryset[:10]
        paginator = Paginator(queryset, 10)
    else:
        paginator = Paginator(queryset, 5)

    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'students/student_list.html', {
        'page_obj': page_obj,
        'role': 'students',
        'limit': limit,
        'query': query,
        'total_students': Student.objects.count(),
        'total_teachers': Teacher.objects.count(),
    })


def teachers_list(request):
    limit = request.GET.get('limit', 'all')
    query = request.GET.get('q', '').strip()

    queryset = Teacher.objects.all().order_by('teacher_id')
    if query:
        queryset = queryset.filter(
            Q(name__icontains=query) |
            Q(teacher_id__icontains=query) |
            Q(department__icontains=query)
        )

    if limit == 'first10':
        queryset = queryset[:10]
        paginator = Paginator(queryset, 10)
    else:
        paginator = Paginator(queryset, 5)

    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'students/student_list.html', {
        'page_obj': page_obj,
        'role': 'teachers',
        'limit': limit,
        'query': query,
        'total_students': Student.objects.count(),
        'total_teachers': Teacher.objects.count(),
    })


def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("students_list")
    else:
        form = StudentForm()
    return render(request, "students/student_form.html", {
        "form": form,
        "title": "Add Student",
        "cancel_url": "students_list",
    })


def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("students_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "students/student_form.html", {
        "form": form,
        "title": "Update Student",
        "cancel_url": "students_list",
    })


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        return redirect("students_list")
    return render(request, "students/student_confirm_delete.html", {
        "record_id": student.student_id,
        "record_name": student.name,
        "record_type": "Student",
        "cancel_url": "students_list",
    })


def teacher_create(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("teachers_list")
    else:
        form = TeacherForm()
    return render(request, "students/student_form.html", {
        "form": form,
        "title": "Add Teacher",
        "cancel_url": "teachers_list",
    })


def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            return redirect("teachers_list")
    else:
        form = TeacherForm(instance=teacher)
    return render(request, "students/student_form.html", {
        "form": form,
        "title": "Update Teacher",
        "cancel_url": "teachers_list",
    })


def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        teacher.delete()
        return redirect("teachers_list")
    return render(request, "students/student_confirm_delete.html", {
        "record_id": teacher.teacher_id,
        "record_name": teacher.name,
        "record_type": "Teacher",
        "cancel_url": "teachers_list",
    })