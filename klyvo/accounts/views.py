from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from .forms import CustomUserCreationForm, ProfileForm
from .models import CustomUser

def register(request):
    """Inscription utilisateur"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Compte créé pour {username}!')
            login(request, user)
            return redirect('store:home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile(request):
    """Profil utilisateur"""
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profil mis à jour avec succès!')
            return redirect('accounts:profile')
    else:
        form = ProfileForm(instance=request.user)
    
    return render(request, 'accounts/profile.html', {'form': form})

@login_required
def order_history(request):
    """Historique des commandes"""
    orders = request.user.order_set.all().order_by('-created_at')
    return render(request, 'accounts/order_history.html', {'orders': orders})

def signup(request):
    """Vue d'inscription utilisateur"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Compte créé pour {username} ! Vous pouvez maintenant vous connecter.')
            return redirect('accounts:login')
    else:
        form = UserCreationForm()
    
    context = {
        'form': form,
        'page_title': 'Inscription - The Trendy Shop'
    }
    return render(request, 'accounts/signup.html', context)

@login_required
def profile(request):
    """Vue du profil utilisateur"""
    context = {
        'user': request.user,
        'page_title': 'Mon Profil - The Trendy Shop',
    }
    return render(request, 'accounts/profile.html', context)