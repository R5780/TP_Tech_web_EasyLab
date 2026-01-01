from django.contrib.auth.models import User
from django.db import models
from django import forms


class Laboratory(models.Model):
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=250)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    opening_hours = models.TextField()


class UserProfile(models.Model): 
        USER_ROLES = [ ("patient", "Patient"), ("laboratory", "Laboratory"), ] 
        user = models.OneToOneField(User, on_delete=models.CASCADE) 
        role = models.CharField(max_length=20, choices=USER_ROLES) 
        laboratory = models.OneToOneField("Laboratory", on_delete=models.CASCADE, null=True, blank=True) 
        
        def __str__(self): return f"{self.user.username} ({self.role})"
    


class Service(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class LaboratoryService(models.Model):
    laboratory = models.ForeignKey(Laboratory, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    prix = models.DecimalField(max_digits=10, decimal_places=2 , default=0)
    # tu peux ajouter d’autres infos : délai, disponibilité, etc.

    
class LabSearchForm(forms.Form):
    city = forms.CharField(required=False)
    service = forms.ModelChoiceField(queryset=Service.objects.all(),required=False)


