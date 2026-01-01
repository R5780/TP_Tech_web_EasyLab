from django.db import models
from EasyLab.accounts.models import PatientProfile
from Laboratories.models import Laboratory, Service

class Appointment(models.Model):
    STATUS_CHOICES = [
        ("pending", "En attente"),
        ("confirmed", "Confirmé"),
        ("completed", "Terminé"),
    ]

    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE)
    laboratory = models.ForeignKey(Laboratory, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    def __str__(self):
        return f"{self.patient.user.username} - {self.service.name} ({self.status})"
