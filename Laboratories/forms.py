from django import forms
from .models import Service
from django.contrib.auth.models import User
from .models import Laboratory, UserProfile , LaboratoryService, Service


class LabSearchForm(forms.Form):
    city = forms.CharField(required=False)
    service = forms.ModelChoiceField(queryset=Service.objects.all(),required=False)

class LaboratoryRegistrationForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField()

    class Meta:
        model = Laboratory
        fields = ["name", "city", "address", "phone", "email", "latitude", "longitude", "opening_hours"]

    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data["username"],
            password=self.cleaned_data["password"],
            email=self.cleaned_data["email"]
        )
        laboratory = super().save(commit=commit)
        UserProfile.objects.create(user=user, role="laboratory", laboratory=laboratory)
        return laboratory


def save(self, commit=True):
        # Créer le compte utilisateur
        user = User.objects.create_user(
            username=self.cleaned_data["username"],
            password=self.cleaned_data["password"],
            email=self.cleaned_data["email"]
        )
        # Créer le laboratoire
        laboratory = super().save(commit=commit)
        # Lier le profil
        UserProfile.objects.create(user=user, role="laboratory", laboratory=laboratory)
        return laboratory

class LaboratoryServiceForm(forms.ModelForm):
     class Meta: 
        model = LaboratoryService 
        fields = ["service", "prix"]


class LaboratoryServiceForm(forms.ModelForm): 

    class Meta: 
        model = LaboratoryService 
        fields = ["service", "prix"]
