
from django.db import models

# Create your models here.
class employees(models.Model):
    emp_id = models.CharField(max_length=20)
    name = models.CharField(max_length=20)
    designation = models.CharField(max_length=20)

    def __str__(self):
        return self.name