from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import PatientProfile

@receiver(post_save, sender=User)
def create_patient_profile(sender, instance, created, **kwargs):
    if created:
        PatientProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_patient_profile(sender, instance, **kwargs):
    # si le profil existe déjà, on le sauvegarde
    try:
        instance.patientprofile.save()
    except PatientProfile.DoesNotExist:
        PatientProfile.objects.create(user=instance)
