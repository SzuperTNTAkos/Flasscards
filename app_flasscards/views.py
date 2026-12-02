from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def home_view(request):
    return render(request, 'pages/home.html', {})

def create_view(request):
    return render(request, 'pages/create.html', {})

def register_view(request):
    next = request.GET.get('next') or request.POST.get('next', '')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            login(request, form.save())
            return redirect(next or '/')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form, 'next': next})

def forgot_password_view(request):
    return render(request, 'registration/resetpassword.html', {})