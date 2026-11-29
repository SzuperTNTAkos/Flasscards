from django.shortcuts import render
from django.http import HttpResponse

def home_view(request):
    return render(request, 'pages/home.html', {})

def create_view(request):
    return render(request, 'pages/create.html', {})