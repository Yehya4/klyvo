from decimal import Decimal
from django.conf import settings
from store.models import Product

class Cart:
    """Classe pour gérer le panier de l'utilisateur"""
    
    def __init__(self, request):
        """Initialiser le panier"""
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            # Sauvegarder un panier vide dans la session
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart
    
    def add(self, product, quantity=1, update_quantity=False):
        """Ajouter un produit au panier ou mettre à jour sa quantité"""
        product_id = str(product.id)
        
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.price)
            }
        
        if update_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        
        self.save()
    
    def save(self):
        """Marquer la session comme modifiée"""
        self.session.modified = True
    
    def remove(self, product):
        """Supprimer un produit du panier"""
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()
    
    def __iter__(self):
        """Itérer sur les éléments du panier et récupérer les produits depuis la base de données"""
        product_ids = self.cart.keys()
        # Récupérer les objets produit et les ajouter au panier
        products = Product.objects.filter(id__in=product_ids)
        cart = self.cart.copy()
        
        for product in products:
            cart[str(product.id)]['product'] = product
        
        for item in cart.values():
            item['price'] = Decimal(item['price'])
            item['total_price'] = item['price'] * item['quantity']
            yield item
    
    def __len__(self):
        """Compter tous les éléments dans le panier"""
        return sum(item['quantity'] for item in self.cart.values())
    
    def get_total_price(self):
        """Calculer le prix total des éléments du panier"""
        return sum(
            Decimal(item['price']) * item['quantity'] 
            for item in self.cart.values()
        )
    
    def clear(self):
        """Supprimer le panier de la session"""
        del self.session[settings.CART_SESSION_ID]
        self.save()
    
    def get_item_count(self):
        """Obtenir le nombre total d'articles (pour le badge)"""
        return len(self)
    
    def is_empty(self):
        """Vérifier si le panier est vide"""
        return len(self.cart) == 0
