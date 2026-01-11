from django.shortcuts import render
from wapp.models import HOD
from django.http import JsonResponse


# Create your views here.

def hod_list(request):
    hod = HOD.objects.all()
    data = {
        'name' : list(hod.values())
    }
    return JsonResponse(data)

def hod_details(request, pk):
    hods = HOD.objects.get(pk=pk)
    data = {
        'name' : hods.name,
        'description' : hods.description,
        'active' : hods.active
    }
    return JsonResponse(data)





