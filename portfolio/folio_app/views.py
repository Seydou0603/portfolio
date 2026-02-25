# views.py
from django.shortcuts import render
from .models import (
    Social_Links,  # Nom corrigé
    ContactInfo,
    Certificats,
    Experience,
    Formation,
    Competence,
    Profile,
    Competences,
)
from django.core.paginator import Paginator

def home_view(request):
    # Pagination des projets
    context = {
        'social_links': Social_Links.load(),
        'contact': ContactInfo.load(),
        'certificats': Certificats.objects.all().order_by('-date'),
        'profile': Profile.objects.first() or None,
        'experiences': Experience.objects.all(),
        'formations': Formation.objects.all().order_by('-periode'),
        'competences': Competence.objects.all(),
        'competence2': Competences.objects.all(),
    }
    return render(request, 'index.html', context)