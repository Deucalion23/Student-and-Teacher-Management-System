from django import forms
from .models import Student, Teacher


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['student_id', 'name', 'age', 'course', 'email', 'year_level']
        widgets = {
            'age': forms.NumberInput(attrs={'min': 1, 'max': 100}),
            'year_level': forms.NumberInput(attrs={'min': 1, 'max': 4}),
            'email': forms.EmailInput(attrs={'placeholder': 'student@domain.com'}),
        }

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is None or age < 1 or age > 100:
            raise forms.ValidationError("Age must be between 1 and 100.")
        return age

    def clean_year_level(self):
        year_level = self.cleaned_data.get('year_level')
        if year_level is None or year_level < 1 or year_level > 4:
            raise forms.ValidationError("Year level must be between 1 and 4.")
        return year_level

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if email.endswith('@example.com'):
            raise forms.ValidationError("Please enter an actual email address.")
        return email


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['teacher_id', 'name', 'age', 'department', 'email']
        widgets = {
            'age': forms.NumberInput(attrs={'min': 1, 'max': 100}),
            'email': forms.EmailInput(attrs={'placeholder': 'teacher@domain.com'}),
        }

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is None or age < 1 or age > 100:
            raise forms.ValidationError("Age must be between 1 and 100.")
        return age

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if email.endswith('@example.com'):
            raise forms.ValidationError("Please enter an actual email address.")
        return email