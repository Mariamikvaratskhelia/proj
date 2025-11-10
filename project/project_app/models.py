from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    enrollment_date = models.DateField()

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=100)
    credits = models.FloatField()
    is_active = models.BooleanField()
    
    def __str__(self):
        return self.title


class Professor(models.Model):
    full_name = models.CharField(max_length=100)
    salary = models.FloatField()
    hire_date = models.DateTimeField()

    def __str__(self):
        return self.full_name
