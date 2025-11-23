from django.db import models

# Create your models here.
class Student(models.Model):
    student_ID = models.CharField(max_length=20)
    name = models.CharField(max_length=20)
    branch = models.CharField(max_length=20)

    def __str__(self):
        return self.name

