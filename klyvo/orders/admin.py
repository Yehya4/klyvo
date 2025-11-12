from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    """Inline pour les éléments de commande"""
    model = OrderItem
    extra = 0
    readonly_fields = ['product', 'price', 'quantity', 'get_cost']
    
    def get_cost(self, obj):
        return f"{obj.get_cost()} DH"
    get_cost.short_description = 'Total'

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Administration des commandes"""
    
    list_display = [
        'id',
        'full_name',
        'status',
        'total_price',  # Utilise le champ du modèle
        'created',      # Utilise le champ du modèle
    ]
    
    list_filter = [
        'status',
        'city',         # Utilise le champ city au lieu de delivery_zone
        'created',      # Utilise le champ created au lieu de created_at
    ]
    
    search_fields = [
        'id',
        'first_name',
        'last_name',
        'email',
        'phone',
    ]
    
    readonly_fields = [
        'created',      # Champ qui existe dans le modèle
        'updated',      # Champ qui existe dans le modèle
        'get_total_cost',  # Méthode personnalisée
        'full_name',    # Propriété du modèle
    ]
    
    fieldsets = (
        ('Informations Commande', {
            'fields': ('id', 'status', 'created', 'updated')
        }),
        ('Informations Client', {
            'fields': ('user', 'first_name', 'last_name', 'email', 'phone', 'full_name')
        }),
        ('Adresse de Livraison', {
            'fields': ('address', 'city', 'postal_code')
        }),
        ('Détails Financiers', {
            'fields': ('total_price', 'get_total_cost', 'notes')
        }),
    )
    
    inlines = [OrderItemInline]
    
    def get_total_cost(self, obj):
        """Méthode pour afficher le coût total calculé"""
        return f"{obj.get_total_cost()} DH"
    get_total_cost.short_description = 'Total Calculé'

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    """Administration des éléments de commande"""
    
    list_display = [
        'id',
        'order',
        'product',
        'price',
        'quantity',
        'get_cost',
    ]
    
    list_filter = [
        'order__status',
        'product__category',
    ]
    
    search_fields = [
        'order__id',
        'product__name',
    ]
    
    def get_cost(self, obj):
        return f"{obj.get_cost()} DH"
    get_cost.short_description = 'Total'
