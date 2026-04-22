from django.db import models

class Student(models.Model):
    student_id = models.IntegerField()
    student_name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)

    