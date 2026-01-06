from django.db import models

# Create your models here.

class Cat(models.Model):
    name = models.CharField(max_length=100)
    breed = models.CharField(max_length=100)
    description = models.TextField(max_length=250)
    age = models.IntegerField()


    def __str__(self): # string dudnder method
        return self.name # to return the name of the cat instance