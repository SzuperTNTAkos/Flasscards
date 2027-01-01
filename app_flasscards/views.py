from django.core.signals import request_started
from django.middleware.csrf import _does_token_match
from app_flasscards.models import Deck, Flasscard, Language, History
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import Group, User
from django.contrib.auth.decorators import login_required
from django.db.models import Q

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
    context = {'history': []}
    if request.user.is_authenticated:
        context['history'] = History.objects.filter(user=request.user, deck__name__icontains=(request.GET.get('search') or '')).order_by('last_visit')[:25]
    return render(request, 'pages/home.html', context)

@login_required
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
            'visibility': [],
        }
        error_occured = False
        for key in ['name', 'native_lang', 'foreign_lang', 'visibility']:
            if key not in request.POST.keys() or request.POST[key] == '':
                errors[key].append('This field is required.')
                error_occured = True

        name = ''
        if 'name' in request.POST.keys():
            name = request.POST['name']
            if len(name) > 150:
                errors['name'].append('This name is too long.')
                error_occured = True
            elif Deck.objects.filter(name=name, author=request.user).exists():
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

        visibility = ''
        if 'visibility' in request.POST.keys():
            visibility = request.POST['visibility']
            if visibility != 'private' and visibility != 'public':
                errors['visibility'].append('Visiblity must be either private or public.')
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
        created_deck = Deck.objects.create(
            author = request.user,
            name = name,
            visibility = visibility,
            native_lang = Language.objects.get(id=native_lang),
            foreign_lang = Language.objects.get(id=foreign_lang),
        )
        return redirect(f'/create_flasscard/{created_deck.id}')
        
@login_required
def create_flasscard_view(request, deck_id):
    if request.method == 'GET':
        return render(request, 'pages/create_flasscard.html', {
            'edit': False,
            'deck_id': deck_id
        })
    if request.method == 'POST':
        errors = {
            'base': [],
            'native_text': [],
            'foreign_text': [],
        }
        error_occured = False
        for key in ['native_text', 'foreign_text']:
            if key not in request.POST.keys() or request.POST[key] == '':
                errors[key].append('This field is required.')
                error_occured = True
            elif len(request.POST[key]) > 200:
                errors[key].append('This text is too long.')
                error_occured = True
        if not Deck.objects.filter(id=deck_id, author=request.user).exists():
            errors['base'].append('This deck does not exist or you have no authority to add a flasscard to it.')
            error_occured = True
        else:
            native_text = request.POST['native_text']
            foreign_text = request.POST['foreign_text']
            if Flasscard.objects.filter(deck_id=deck_id, native_text=native_text, foreign_text=foreign_text): #deck-id-id
                errors['base'].append('The exact same card has already been created in this deck.')
                error_occured = True
            parsed_errors = {}
        success = False
        if error_occured:
            parsed_errors = {
                'base': '',
                'native_text': '',
                'foreign_text': '',
            }
            for key in errors:
                if errors[key]:
                    parsed_errors[key] = f'<ul><li>{'</li><li>'.join(errors[key])}</li></ul>'
                else:
                    parsed_errors[key] = ''
        else:
            Flasscard.objects.create(
                deck=Deck.objects.filter(id=deck_id).get(),
                native_text = native_text,
                foreign_text = foreign_text,
            )
            success = True

        return render(request, 'pages/create_flasscard.html', {
            'errors': parsed_errors,
            'success': success,
            'edit': False,
            'deck_id': deck_id
        })

def deck_view(request, deck_id):
    this_deck = Deck.objects.filter(id=deck_id)
    if this_deck.filter(Q(visibility='public') | (Q(author=request.user) if request.user.is_authenticated else Q(pk__isnull=True))).exists():
        deck = this_deck.get()
        return render(request, 'pages/deck.html', {
            'flasscards': list(Flasscard.objects.filter(deck=deck).values())
        })

def view_deck_view(request, deck_id):
    if request.method == 'GET':
        deck_object = Deck.objects.filter(id=deck_id)
        if deck_object.exists():
            deck = deck_object.get()
            if ((deck.visibility == 'public') or (deck.author == request.user)):
                return render(request, 'pages/view_deck.html', {
                    'flasscards': list(Flasscard.objects.filter(deck=deck).values()),
                    'owns_deck': deck.author == request.user,
                    'deck_id': deck_id
                })
    if request.method == 'POST':
        if request.POST['action'] == 'study':
            if Deck.objects.filter(Q(id=deck_id) & (Q(visibility='public') | (Q(author=request.user) if request.user.is_authenticated else Q(pk__isnull=True)))).exists():
                if request.user.is_authenticated:
                    deck = Deck.objects.get(id=deck_id)
                    History.objects.get_or_create(user=request.user, deck=deck)
                return redirect(f'/deck/{deck_id}')
            else: return redirect('https://http.cat/404')
        elif request.POST['action'] == 'delete':
            deck_object = Deck.objects.filter(id=deck_id, author=request.user)
            if deck_object.exists():
                deck_object.delete()
                return redirect('/')


@login_required
def edit_flasscard_view(request, flasscard_id):
    flasscard = Flasscard.objects.filter(id=flasscard_id).get()
    if flasscard.deck.author == request.user:
        if request.method == 'GET':
            return render(request, 'pages/create_flasscard.html', {
                'native_text': flasscard.native_text,
                'foreign_text': flasscard.foreign_text,
                'edit': True,
                'deck_id': flasscard.deck_id
            })
        if request.method == 'POST':
            if request.POST['action'] == 'edit':
                flasscard.native_text = request.POST['native_text']
                flasscard.foreign_text = request.POST['foreign_text']
                flasscard.save()
            elif request.POST['action'] == 'delete':
                flasscard.delete()
            return redirect(f'/view_deck/{flasscard.deck_id}')

def user_decks_view(request, user_id):
    user_object = User.objects.filter(id=user_id)
    if user_object.exists():
        return render(request, 'pages/user_decks.html', {
            'decks': list(Deck.objects.filter(author_id=user_id).all()),
            'author': user_object.get(),
            'viewer': request.user,
        })

@login_required
def account_view(request):
    return render(request, 'account/account.html', {
        'user_id': request.user.id
    })