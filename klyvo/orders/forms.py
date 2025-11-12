from django import forms
from .models import Order

class OrderCreateForm(forms.ModelForm):
    """Formulaire de création de commande"""
    
    class Meta:
        model = Order
        fields = [
            'first_name', 'last_name', 'email', 'phone',
            'address', 'city', 'postal_code', 'notes'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre prénom'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Votre nom'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'votre@email.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+212 6XX XXX XXX'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Adresse complète de livraison'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ville'
            }),
            'postal_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Code postal (optionnel)'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Notes pour la livraison (optionnel)'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Rendre certains champs obligatoires
        required_fields = ['first_name', 'last_name', 'email', 'phone', 'address', 'city']
        for field_name in required_fields:
            self.fields[field_name].required = True
        
        # Ajouter des labels personnalisés
        self.fields['first_name'].label = 'Prénom *'
        self.fields['last_name'].label = 'Nom *'
        self.fields['email'].label = 'Email *'
        self.fields['phone'].label = 'Téléphone *'
        self.fields['address'].label = 'Adresse de livraison *'
        self.fields['city'].label = 'Ville *'
        self.fields['postal_code'].label = 'Code postal'
        self.fields['notes'].label = 'Notes de livraison'
