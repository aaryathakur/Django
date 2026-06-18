from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name = models.CharField(null=True, max_length=100)
    last_name = models.CharField(null=True, max_length=100)
    photo = models.ImageField(upload_to='images/')
    designation = models.CharField(null=True, max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    phone_number = models.CharField(max_length=15, unique=True, blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"