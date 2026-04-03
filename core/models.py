from django.db import models

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length = 100)

    def __str__(self):
        return self.title

class Student(models.Model):
    name = models.CharField(max_length = 100)
    course = models.ManyToManyField(Course)

    def __str__(self):
        return self.name
    
