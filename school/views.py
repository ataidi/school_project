from django.shortcuts import render, redirect
from .models import Student


def home(request):
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        student_name = request.POST.get('student_name')
        course = request.POST.get('course')

        Student.objects.create(
            student_id=student_id,
            student_name=student_name,
            course=course
        )

       

    return render(request, "home.html")


