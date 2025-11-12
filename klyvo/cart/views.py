from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from store.models import Product
from .cart import Cart

def get_cart(request):
    """Fonction utilitaire pour récupérer le panier"""
    return Cart(request)

def cart_detail(request):
    """Vue détail du panier"""
    cart = Cart(request)
    
    # Calculer les totaux
    for item in cart:
        item['update_quantity_form'] = {
            'quantity': item['quantity'],
            'update': True
        }
    
    context = {
        'cart': cart,
        'page_title': 'Mon Panier - Klyvo',
    }
    
    return render(request, 'cart/cart_detail.html', context)

@require_POST
def add_to_cart(request, product_id):
    """Ajouter un produit au panier"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id, is_active=True)
    
    # Récupérer la quantité depuis le formulaire
    quantity = int(request.POST.get('quantity', 1))
    
    # Ajouter au panier
    cart.add(product=product, quantity=quantity)
    
    # Message de succès
    messages.success(
        request, 
        f'{product.name} a été ajouté à votre panier avec succès !'
    )
    
    # Redirection
    next_url = request.POST.get('next')
    if next_url:
        return redirect(next_url)
    
    return redirect('cart:cart_detail')

@require_POST
def remove_from_cart(request, product_id):
    """Retirer un produit du panier"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    # Retirer du panier
    cart.remove(product)
    
    # Message de succès
    messages.success(
        request, 
        f'{product.name} a été retiré de votre panier.'
    )
    
    return redirect('cart:cart_detail')

@require_POST
def update_cart(request, product_id):
    """Mettre à jour la quantité d'un produit dans le panier"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    
    # Récupérer la nouvelle quantité
    quantity = int(request.POST.get('quantity', 1))
    
    if quantity > 0:
        # Mettre à jour la quantité
        cart.add(product=product, quantity=quantity, update_quantity=True)
        messages.success(
            request, 
            f'Quantité de {product.name} mise à jour.'
        )
    else:
        # Supprimer si quantité = 0
        cart.remove(product)
        messages.success(
            request, 
            f'{product.name} a été retiré de votre panier.'
        )
    
    return redirect('cart:cart_detail')

def clear_cart(request):
    """Vider complètement le panier"""
    cart = Cart(request)
    cart.clear()
    
    messages.success(request, 'Votre panier a été vidé avec succès.')
    
    return redirect('cart:cart_detail')

# Vue AJAX pour les actions rapides
@csrf_exempt
def cart_ajax(request):
    """Gestion AJAX du panier"""
    if not request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.method != 'POST':
        return JsonResponse({'error': 'Requête invalide'}, status=400)
    
    action = request.POST.get('action')
    product_id = request.POST.get('product_id')
    
    if not action or not product_id:
        return JsonResponse({'error': 'Paramètres manquants'}, status=400)
    
    try:
        cart = Cart(request)
        product = get_object_or_404(Product, id=product_id, available=True)
        
        if action == 'add':
            quantity = int(request.POST.get('quantity', 1))
            cart.add(product=product, quantity=quantity)
            message = f'{product.name} ajouté au panier'
            
        elif action == 'remove':
            cart.remove(product)
            message = f'{product.name} retiré du panier'
            
        elif action == 'update':
            quantity = int(request.POST.get('quantity', 1))
            if quantity > 0:
                cart.add(product=product, quantity=quantity, update_quantity=True)
                message = f'Quantité mise à jour'
            else:
                cart.remove(product)
                message = f'{product.name} retiré du panier'
                
        elif action == 'clear':
            cart.clear()
            message = 'Panier vidé'
            
        else:
            return JsonResponse({'error': 'Action non reconnue'}, status=400)
        
        return JsonResponse({
            'success': True,
            'message': message,
            'cart_count': len(cart),
            'cart_total': str(cart.get_total_price()),
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
