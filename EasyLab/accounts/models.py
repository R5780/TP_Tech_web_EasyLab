from django.db import models
from django.contrib.auth.models import User


class PatientProfile(models.Model): 
    user = models.OneToOneField(User, on_delete=models.CASCADE) 
    phone = models.CharField(max_length=20, blank=True, null=True) 
    address = models.CharField(max_length=250, blank=True, null=True) 
    date_of_birth = models.DateField(blank=True, null=True) 
    gender = models.CharField(max_length=10, choices=[("M", "Male"), ("F", "Female")], blank=True, null=True) 
    city = models.CharField(max_length=100, blank=True, null=True) 
    latitude = models.FloatField(blank=True, null=True) 
    longitude = models.FloatField(blank=True, null=True)


    def __str__(self): 
        return f"{self.user.username} - {self.city}"
    
    



