from django.db import models

# Create your models here.

class Student(models.Model):
    Student_id=models.CharField(max_length=10)
    student_name=models.CharField(max_length=20)
    student_sch=models.CharField(max_length=25)

    def __str__(self):
        return self.student_name
