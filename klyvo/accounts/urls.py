from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    # Connexion utilisateur
    path('connexion/', auth_views.LoginView.as_view(
        template_name='accounts/login.html',
        redirect_authenticated_user=True
    ), name='login'),
    
    # Déconnexion
    path('deconnexion/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Inscription
    path('inscription/', views.signup, name='signup'),
    
    # Profil utilisateur
    path('profil/', views.profile, name='profile'),
]
