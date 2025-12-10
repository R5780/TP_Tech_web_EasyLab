from django.shortcuts import render, get_object_or_404
from .models import Laboratory, Service
from .forms import LabSearchForm
from django.core.paginator import Paginator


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
            labs = labs.filter(available_services=service)

    return render(request, "laboratories/search.html", {'form': form, 'labs': labs})


