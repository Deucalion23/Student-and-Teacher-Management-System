from django.db import models


class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True, null=True, blank=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    email = models.EmailField()
    year_level = models.IntegerField()

    def __str__(self):
        return f"{self.student_id} - {self.name}"


class Teacher(models.Model):
    teacher_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    department = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return f"{self.teacher_id} - {self.name}"