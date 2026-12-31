"""
URL configuration for pro_flasscards project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app_flasscards.views import register_view, password_reset_done_view, home_view, create_deck_view, create_flasscard_view, deck_view, view_deck_view, edit_flasscard_view, account_view, user_decks_view
from django.contrib.auth import views

urlpatterns = [
    path('admin/', admin.site.urls, name='admin'),
    
    path('login/', views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('register/', register_view, name='register'),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path("password_reset/", views.PasswordResetView.as_view(template_name='password_reset/password_reset.html'), name="password_reset"),
    path("password_reset_done", password_reset_done_view, name='password_reset_done'),
    path("password_reset_complete/", views.PasswordResetCompleteView.as_view(template_name='password_reset/password_reset_complete.html'), name='password_reset_complete'),
    path("password_reset_confirm/<uidb64>/<token>", views.PasswordResetConfirmView.as_view(template_name='password_reset/password_reset_confirm.html'), name='password_reset_confirm'),

    path('', home_view, name='home'),
    path('create_deck/', create_deck_view, name='create_deck'),
    path('create_flasscard/<deck_id>', create_flasscard_view, name='create_flasscard'),
    path('view_deck/<deck_id>', view_deck_view, name='view_deck'),
    path('deck/<deck_id>', deck_view, name='study_deck'),
    path('edit_flasscard/<flasscard_id>', edit_flasscard_view, name='edit_flasscard'),
    path('decks/<user_id>', user_decks_view, name='user_decks'),

    path('account/', account_view, name='account'),
]
