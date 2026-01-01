from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Appointment
from .forms import AppointmentForm
from EasyLab.accounts.models import PatientProfile

@login_required
def book_appointment(request):
    patient_profile = getattr(request.user, "patientprofile", None)
    if not patient_profile:
        return redirect("edit_profile")

    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient_profile
            appointment.save()
            return redirect("my_appointments")
    else:
        form = AppointmentForm()

    return render(request, "appointments/book_appointment.html", {"form": form})


@login_required
def my_appointments(request):
    patient_profile = getattr(request.user, "patientprofile", None)
    appointments = Appointment.objects.filter(patient=patient_profile)
    return render(request, "appointments/my_appointments.html", {"appointments": appointments})


@login_required
def lab_appointments(request):
    user_profile = getattr(request.user, "userprofile", None)
    if not user_profile or user_profile.role != "laboratory":
        return redirect("home")

    appointments = Appointment.objects.filter(laboratory=user_profile.laboratory)
    return render(request, "appointments/lab_appointments.html", {"appointments": appointments})
