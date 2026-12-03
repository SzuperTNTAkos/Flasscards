from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import Group, User

from validate_email import validate_email

def home_view(request):
    return render(request, 'pages/home.html', {})

def create_view(request):
    return render(request, 'pages/create.html', {})

def register_view_old(request):
    next = request.GET.get('next') or request.POST.get('next', '')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            login(request, form.save())
            return redirect(next or '/')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/register.html', {'form': form, 'next': next})

def register_view(request):
    next = request.GET.get('next') or request.POST.get('next', '')

    if request.method == "GET":
        return render(request, 'registration/register.html')
    
    if request.method == "POST":
        errors = {
            'email': [],
            'password': [],
            'username': [],
            'password2': [],
        }
        error_occured = False
        for key in ['email', 'password', 'username']:
            if key not in request.POST.keys():
                errors[key].append ('This field is required.')
                error_occured = True

        email = ''
        if 'email' in request.POST.keys():
            email = request.POST['email']
            if not validate_email(email):
                errors['email'].append('This email does not exist. Please check that it has not been mistyped.')
                error_occured = True

        username = ''
        if 'username' in request.POST.keys():
            username = request.POST['username']
            if User.objects.filter(username=username).exists():
                errors['username'].append('This username is already in use.')
                error_occured = True

        password = ''
        if 'password' in request.POST.keys() and 'password2' in request.POST.keys():
            password = request.POST['password']
            if password != request.POST['password2']:
                errors['password2'].append('The two passwords do not match.')
                error_occured = True
        
        if error_occured:
            parsed_errors = {
                'email': '',
                'password': '',
                'username': '',
                'password2': '',
            }
            for key in errors:
                if errors[key]:
                    parsed_errors[key] = f'<ul><li>{'</li><li>'.join(errors[key])}</li></ul>'
                else:
                    parsed_errors[key] = ''
            return render(request, 'registration/register.html', {
                'errors': parsed_errors,
                'next': next,
            })

        user = User.objects.create_user(
            username = username,
            password = password,
            email = email,
        )
        login(request, user)
        return redirect(next or '/')

def forgot_password_view(request):
    return render(request, 'registration/resetpassword.html', {})