from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm  
from django.contrib.auth import logout as auth_logout
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from urllib.request import urlopen
from .forms import PatientProfileForm, SignUpForm
from django.db.models.signals import post_save 
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import PatientProfile
from django.shortcuts import render 
from django.contrib.auth.decorators import login_required 
from Laboratories.models import Laboratory 
from .forms import LabSearchForm 
from .models import PatientProfile 
from utils.distance import haversine_km 
from utils.geocoding import geocode_address


# Create your views here.
def signup(request):
    form=SignUpForm()
    if request.method=='POST':
        form=SignUpForm(request.POST)
        if form.is_valid():     
            user=form.save()
            auth_login(request,user)  
            return redirect('home')
        
            
    return render(request, 'accounts/signup.html',{'form':form})  

@login_required 
def my_account(request): 
    return render(request, "home/home.html")

def custom_logout(request):
    auth_logout(request)
    return redirect('home')

def create_patient_profile(sender, instance, created, **kwargs):
     if created: PatientProfile.objects.create(user=instance)

def profile(request): 
    return render(request, "accounts/profile.html")
     
@receiver(post_save, sender=User)
def save_patient_profile(sender, instance, **kwargs):
    instance.patientprofile.save()


@login_required
def edit_profile(request):
    profile, created = PatientProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = PatientProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = PatientProfileForm(instance=profile)

    return render(request, "accounts/edit_profile.html", {"form": form})


@login_required
def find_nearest_lab(request):
    form = LabSearchForm(request.GET or None)
    user = request.user

    # Assurer coords patient
    profile = getattr(user, "patientprofile", None)
    if not profile:
        # Créer si manquant (optionnel)
        # profile = PatientProfile.objects.create(user=user)
        return render(request, "laboratories/search.html", {
            "form": form,
            "error": "Votre profil patient est manquant."
        })

    if not (profile.latitude and profile.longitude):
        full_address = f"{profile.address or ''} {profile.city or ''}".strip()
        if not full_address:
            return render(request, "laboratories/search.html", {
                "form": form,
                "error": "Veuillez compléter votre adresse et ville dans votre profil."
            })
        lat, lon = geocode_address(full_address)
        if not lat:
            return render(request, "laboratories/search.html", {
                "form": form,
                "error": "Adresse introuvable. Vérifiez votre profil."
            })
        profile.latitude, profile.longitude = lat, lon
        profile.save()

    labs = Laboratory.objects.exclude(latitude__isnull=True).exclude(longitude__isnull=True)

    selected_service = None
    max_dist = None
    if form.is_valid():
        selected_service = form.cleaned_data.get("service")
        max_dist = form.cleaned_data.get("max_distance_km")
        if selected_service:
            labs = labs.filter(available_services=selected_service)

    # Calcul distances
    results = []
    for lab in labs:
        if lab.latitude is None or lab.longitude is None:
            continue
        d = haversine_km(profile.latitude, profile.longitude, lab.latitude, lab.longitude)
        if max_dist and d > max_dist:
            continue
        results.append({"lab": lab, "distance_km": round(d, 2)})

    # Trier par distance
    results.sort(key=lambda x: x["distance_km"])

    return render(request, "laboratories/search.html", {
        "form": form,
        "results": results,
        "selected_service": selected_service
    })


