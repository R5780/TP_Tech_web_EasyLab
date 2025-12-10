from django import forms
from .models import Service

class LabSearchForm(forms.Form):
    city = forms.CharField(required=False)
    service = forms.ModelChoiceField(queryset=Service.objects.all(),required=False)
