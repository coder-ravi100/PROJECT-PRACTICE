from django.db import models

# Create your models here.

#FOREIGN KEY
class ManuFacturer(models.Model):
    name = models.CharField(max_length = 100)

    def __str__(self):
        return self.name

class Car(models.Model):
    car = models.CharField(max_length = 100)
    company_that_makes_it = models.ForeignKey(ManuFacturer,on_delete=models.CASCADE)

    def __str__(self):
        return self.car
