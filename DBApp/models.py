from django.db import models

# Create your models here.
class Employee(models.Model):
    empno=models.IntegerField()
    empname=models.CharField(max_length=20)
    salary=models.IntegerField(null=True)

def __str__(self):
    return self.empname