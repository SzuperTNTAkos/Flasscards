from django.middleware.csrf import _does_token_match
from app_flasscards.models import Deck, Flasscard, Language
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import Group, User
from django.contrib.auth.decorators import login_required

from validate_email import validate_email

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

def password_reset_done_view(request):
    return render(request, 'password_reset/password_reset_done.html', {})

def home_view(request):
    return render(request, 'pages/home.html', {})

def create_deck_view(request):
    if request.method == "GET":
        return render(request, 'pages/create_deck.html', {
            'languages': Language.objects.all().order_by('name')
        })
    elif request.method == "POST":
        errors = {
            'name': [],
            'native_lang': [],
            'foreign_lang': [],
        }
        error_occured = False
        for key in ['name', 'native_lang', 'foreign_lang']:
            print(f'I{request.POST[key]}I')
            if key not in request.POST.keys() or request.POST[key] == '':
                errors[key].append('This field is required.')
                error_occured = True

        name = ''
        if 'name' in request.POST.keys():
            name = request.POST['name']
            if Deck.objects.filter(name=name, author_id=request.user).exists():
                errors['name'].append('You already have a deck with this name.')
                error_occured = True
        
        native_lang = ''
        if 'native_lang' in request.POST.keys():
            native_lang = request.POST['native_lang']
            if not Language.objects.filter(id=native_lang).exists():
                errors['native_lang'].append('This language does not exist.')
                error_occured = True
        
        foreign_lang = ''
        if 'foreign_lang' in request.POST.keys():
            foreign_lang = request.POST['foreign_lang']
            if not Language.objects.filter(id=foreign_lang).exists():
                errors['foreign_lang'].append('This language does not exist.')
                error_occured = True

        if request.user and not request.user.is_authenticated:
            redirect('/login/?next=create_deck')

        if error_occured:
            parsed_errors = {
                'name': '',
                'native_lang': '',
                'foreign_lang': '',
            }
            for key in errors:
                if errors[key]:
                    parsed_errors[key] = f'<ul><li>{'</li><li>'.join(errors[key])}</li></ul>'
                else:
                    parsed_errors[key] = ''
            return render(request, 'pages/create_deck.html', {
                'errors': parsed_errors,
                'languages': Language.objects.all().order_by('name'),
            })
        Deck.objects.create(
            author_id = request.user,
            name = name,
            visibility = 'public',
            native_lang = Language.objects.get(id=native_lang),
            foreign_lang = Language.objects.get(id=foreign_lang),
        )
        return render(request, 'pages/home.html', {})
        

def create_flasscard_view(request):
    return render(request, 'pages/create_flasscard.html', {})