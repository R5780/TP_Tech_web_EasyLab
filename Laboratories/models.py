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
    available_services = models.ManyToManyField("Service")
  

class Service(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name
    
class LabSearchForm(forms.Form):
    city = forms.CharField(required=False)
    service = forms.ModelChoiceField(queryset=Service.objects.all(),required=False)


