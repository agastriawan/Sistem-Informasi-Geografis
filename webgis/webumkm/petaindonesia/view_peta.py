from django.shortcuts import render
from django.http import HttpResponse
from .models import Provinsi

def petasatu(request):
    return render(request, 'petaindonesia/petasatu.html')

def petadua(request):
    return render(request, 'petaindonesia/petadua.html')

def peta_provinsi(request):
    provinsi_list = list(
        Provinsi.objects.order_by('id').values('id', 'name', 'latitude', 'longitude')
    )
    return render(request, 'petaindonesia/peta_provinsi.html', {
        'provinsi_list': provinsi_list,
    })

def petani_jawa(request):
    return render(request, 'petaindonesia/petani_jawa.html')
