from django.db import models
from django.http import HttpResponse

# Create your models here.
class Student(models.Model):
    SNO=models.CharField(max_length=5)
    SNAME=models.CharField(max_length=20)
    SNUMBER=models.IntegerField
    ADDRESS=models.CharField(max_length=20)