from django.shortcuts import render, get_object_or_404
from .models import Laboratory, LaboratoryService, Service
from .forms import LabSearchForm
from django.core.paginator import Paginator
from .forms import LaboratoryRegistrationForm
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from .models import LaboratoryService 
from .forms import LaboratoryServiceForm
from django.shortcuts import get_object_or_404






def register_laboratory(request):
    if request.method == "POST":
        form = LaboratoryRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")  # redirige vers la page de login
    else:
        form = LaboratoryRegistrationForm()
    return render(request, "register_laboratory.html", {"form": form})



@login_required
def laboratory_dashboard(request):
    user_profile = getattr(request.user, "userprofile", None)
    if not user_profile or user_profile.role != "laboratory":
        return redirect("dashboard_redirect")

    laboratory = user_profile.laboratory
    services = LaboratoryService.objects.filter(laboratory=laboratory)

    if request.method == "POST":
        form = LaboratoryServiceForm(request.POST)
        if form.is_valid():
            lab_service = form.save(commit=False)
            lab_service.laboratory = laboratory
            lab_service.save()
            return redirect("laboratory_dashboard")
    else:
        form = LaboratoryServiceForm()

    return render(request, "laboratory_dashboard.html", {
        "laboratory": laboratory,
        "services": services,
        "form": form
    })



def dashboard_redirect(request):
    role = request.user.userprofile.role
    if role == "laboratory":
        return redirect("laboratory_dashboard")
    elif role == "patient":
        return redirect("patient_dashboard")
    else:
        return redirect("home")  # fallback
    
   

@login_required
def edit_service(request, pk):
    user_profile = getattr(request.user, "userprofile", None)
    if not user_profile or user_profile.role != "laboratory":
        return redirect("dashboard_redirect")

    laboratory = user_profile.laboratory
    service_instance = get_object_or_404(LaboratoryService, pk=pk, laboratory=laboratory)

    if request.method == "POST":
        form = LaboratoryServiceForm(request.POST, instance=service_instance)
        if form.is_valid():
            form.save()
            return redirect("laboratory_dashboard")
    else:
        form = LaboratoryServiceForm(instance=service_instance)

    return render(request, "edit_service.html", {"form": form})


@login_required
def delete_service(request, pk):
    user_profile = getattr(request.user, "userprofile", None)
    if not user_profile or user_profile.role != "laboratory":
        return redirect("dashboard_redirect")

    laboratory = user_profile.laboratory
    service_instance = get_object_or_404(LaboratoryService, pk=pk, laboratory=laboratory)

    if request.method == "POST":
        service_instance.delete()
        return redirect("laboratory_dashboard")

    return render(request, "delete_service.html", {"service": service_instance})





def lab_list(request):
    
    labs = Laboratory.objects.all()   # Récupération de tous les labs
    paginator = Paginator(labs, 6)
    page_number = request.GET.get('page', 1)
    labs  = paginator.page(page_number)

    return render(request, 'laboratories/lab_list.html', {'labs': labs})
    

def lab_detail(request, lab_id):
    
    lab = get_object_or_404(Laboratory, id=lab_id)  # Si l’ID n’existe pas -> erreur 404
    return render(request, 'laboratories/lab_detail.html', {'lab': lab})



def lab_search(request):
    
    form = LabSearchForm(request.GET or None)
    labs = Laboratory.objects.all()

    if form.is_valid():
        city = form.cleaned_data.get('city')
        service = form.cleaned_data.get('service')

        if city:
            labs = labs.filter(city__icontains=city)  # recherche insensible à la casse

        if service:
            labs = labs.filter(laboratoryserviceservice=service)

    return render(request, "laboratories/search.html", {'form': form, 'labs': labs})


