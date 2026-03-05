from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.models import User
from .models import UserProfile

# Page d'accueil après login
@login_required
def home(request):
    return render(request, 'accounts/home.html')

# Inscription
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = User.objects.create_user(username=username, email=email, password=password)
        UserProfile.objects.create(user=user)
        login(request, user)
        messages.success(request, f"Bienvenue {user.username} !")
        return redirect('accounts:dashboard')
    return render(request, 'accounts/register.html')

# Login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('accounts:dashboard')
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect")
    return render(request, 'accounts/login.html')

# Logout
def logout_view(request):
    logout(request)
    return redirect('accounts:login')