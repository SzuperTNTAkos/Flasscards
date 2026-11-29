from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm

def home_view(request):
    return render(request, 'pages/home.html', {})

def create_view(request):
    return render(request, 'pages/create.html', {})

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created successfully! You can now log in.')
            return redirect('/login')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form})