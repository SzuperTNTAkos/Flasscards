from django.shortcuts import render
from django.http import HttpResponse

def home_view(request):
    return render(request, 'home.html', {})

def create_view(request):
    return render(request, 'create.html', {})