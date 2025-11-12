from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils import timezone
from django.core.validators import MinValueValidator
from decimal import Decimal
from store.models import Product

User = get_user_model()

class Order(models.Model):
    """Modèle de commande simplifié pour migration"""
    
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('confirmed', 'Confirmée'),
        ('processing', 'En préparation'),
        ('shipped', 'Expédiée'),
        ('delivered', 'Livrée'),
        ('cancelled', 'Annulée'),
    ]
    
    # === INFORMATIONS CLIENT (existantes) ===
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        verbose_name='Utilisateur'
    )
    first_name = models.CharField('Prénom', max_length=50)
    last_name = models.CharField('Nom', max_length=50)
    email = models.EmailField('Email')
    phone = models.CharField('Téléphone', max_length=20)
    
    # === ADRESSE DE LIVRAISON (existantes) ===
    address = models.CharField('Adresse', max_length=250)
    city = models.CharField('Ville', max_length=100)
    postal_code = models.CharField('Code postal', max_length=20, blank=True)
    
    # === INFORMATIONS COMMANDE (existantes) ===
    status = models.CharField(
        'Statut',
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    total_price = models.DecimalField(
        'Prix total', 
        max_digits=10, 
        decimal_places=2,
        default=Decimal('0.00')
    )
    notes = models.TextField('Notes', blank=True)
    
    # === DATES (existantes) ===
    created = models.DateTimeField('Créée le', auto_now_add=True)
    updated = models.DateTimeField('Modifiée le', auto_now=True)
    
    class Meta:
        ordering = ['-created']
        verbose_name = 'Commande'
        verbose_name_plural = 'Commandes'
    
    def __str__(self):
        return f'Commande #{self.id}'
    
    def get_absolute_url(self):
        return reverse('orders:order_detail', args=[self.id])
    
    def get_total_cost(self):
        """Calculer le coût total à partir des items"""
        return sum(item.get_cost() for item in self.items.all())
    
    @property
    def full_name(self):
        """Nom complet du client"""
        return f'{self.first_name} {self.last_name}'

class OrderItem(models.Model):
    """Élément de commande simplifié"""
    
    order = models.ForeignKey(
        Order,
        related_name='items',
        on_delete=models.CASCADE,
        verbose_name='Commande'
    )
    product = models.ForeignKey(
        Product,
        related_name='order_items',
        on_delete=models.CASCADE,
        verbose_name='Produit'
    )
    price = models.DecimalField('Prix', max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField('Quantité', default=1)
    
    class Meta:
        verbose_name = 'Élément de commande'
        verbose_name_plural = 'Éléments de commande'
    
    def __str__(self):
        return f'{self.quantity}x {self.product.name}'
    
    def get_cost(self):
        """Coût total de cet élément"""
        return self.price * self.quantity
