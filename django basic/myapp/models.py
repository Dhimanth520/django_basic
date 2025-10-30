from django.db import models
from django.core.exceptions import ValidationError

class Student(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    email = models.EmailField()
    city = models.CharField(max_length=50)

    def clean(self):
        if self.age <= 18:
            raise ValidationError("Age must be greater than 18")

    def __str__(self):
        return self.name
