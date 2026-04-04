from django.db import models

# Create your models here.

class Course(models.Model):
    title = models.CharField(max_length = 100, unique = True)

    def __str__(self):
        return self.title

class Student(models.Model):
    name = models.CharField(max_length = 30)
    roll_no = models.IntegerField(unique=True)
    dob = models.DateField()

    course = models.ManyToManyField(Course, through='Enrollment')

    def __str__(self):
        return self.name
    
class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    enrolled_at = models.DateTimeField(auto_now_add = True)
    is_active = models.BooleanField(default = True)

    class Meta:
        unique_together  = ['student','course']
    
    def __num__(self):
        return self.enrolled_at
