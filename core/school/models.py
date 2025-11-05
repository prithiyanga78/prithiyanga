from django.db import models

# Create your models here.
class School_data(models.Model):
    Studentname = models.CharField(max_length=255, unique=True)
    roll_no = models.IntegerField()
    grade = models.CharField(max_length=50)
    address = models.TextField(max_length=200)
    phone = models.IntegerField()