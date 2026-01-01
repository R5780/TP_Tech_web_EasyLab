from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from Laboratories import models
from .models import PatientProfile
from Laboratories.models import Service, UserProfile ,Laboratory

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=[("patient", "Patient"), ("laboratory", "Laboratoire")])

    # Champs spécifiques au laboratoire
    lab_name = forms.CharField(required=False)
    lab_city = forms.CharField(required=False)
    lab_address = forms.CharField(required=False)
    lab_phone = forms.CharField(required=False)
    lab_opening_hours = forms.CharField(required=False)
    lab_latitude = forms.FloatField(required=False) 
    lab_longitude = forms.FloatField(required=False) 

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2", "role"]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()

        role = self.cleaned_data["role"]
        if role == "laboratory":
            laboratory = Laboratory.objects.create(
                name=self.cleaned_data["lab_name"],
                city=self.cleaned_data["lab_city"],
                address=self.cleaned_data["lab_address"],
                phone=self.cleaned_data["lab_phone"],
                opening_hours=self.cleaned_data["lab_opening_hours"],
                email=self.cleaned_data["email"]
            )
            UserProfile.objects.create(user=user, role="laboratory", laboratory=laboratory)
        else:
            UserProfile.objects.create(user=user, role="patient")

        return user



class PatientProfileForm(forms.ModelForm): 
        class Meta: 
            model = PatientProfile 
            fields = ["phone", "address","date_of_birth", "gender",  "city",  "latitude", "longitude" ]


class LabSearchForm(forms.Form):
    service = forms.ModelChoiceField(
        queryset=Service.objects.all(),
        required=False,
        label="Analyse"
    )
    max_distance_km = forms.IntegerField(required=False, initial=50, label="Distance max (km)")
