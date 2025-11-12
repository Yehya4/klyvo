from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from cart.cart import Cart  # Import direct de la classe Cart
from store.models import Product
from .models import Order, OrderItem
from .forms import OrderCreateForm

def order_list(request):
    """Liste des commandes de l'utilisateur"""
    if not request.user.is_authenticated:
        messages.warning(request, 'Vous devez être connecté pour voir vos commandes.')
        return redirect('account:login')
    
    orders = Order.objects.filter(
        user=request.user
    ).order_by('-created')
    
    context = {
        'orders': orders,
        'page_title': 'Mes Commandes - Klyvo',
    }
    
    return render(request, 'orders/order_list.html', context)

def order_detail(request, order_id):
    """Détail d'une commande"""
    order = get_object_or_404(Order, id=order_id)
    
    # Vérifier que l'utilisateur peut voir cette commande
    if request.user.is_authenticated and order.user != request.user:
        messages.error(request, 'Vous ne pouvez pas accéder à cette commande.')
        return redirect('orders:order_list')
    
    context = {
        'order': order,
        'page_title': f'Commande #{order.id} - Klyvo',
    }
    
    return render(request, 'orders/order_detail.html', context)

def checkout(request):
    """Processus de commande"""
    cart = Cart(request)
    
    # Vérifier que le panier n'est pas vide
    if cart.is_empty():
        messages.warning(request, 'Votre panier est vide.')
        return redirect('cart:cart_detail')
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            # Créer la commande
            order = form.save(commit=False)
            
            # Associer l'utilisateur si connecté
            if request.user.is_authenticated:
                order.user = request.user
            
            # Calculer le total
            order.total_price = cart.get_total_price()
            order.save()
            
            # Créer les éléments de commande
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            
            # Vider le panier
            cart.clear()
            
            # Envoyer email de confirmation (optionnel)
            try:
                send_order_confirmation_email(order)
            except:
                pass  # Ne pas faire échouer la commande si l'email ne fonctionne pas
            
            # Message de succès
            messages.success(
                request, 
                f'Votre commande #{order.id} a été créée avec succès ! '
                f'Vous recevrez un appel pour confirmer la livraison.'
            )
            
            return redirect('orders:order_detail', order_id=order.id)
    else:
        # Pré-remplir le formulaire si l'utilisateur est connecté
        initial_data = {}
        if request.user.is_authenticated:
            initial_data.update({
                'first_name': request.user.first_name,
                'last_name': request.user.last_name,
                'email': request.user.email,
            })
        
        form = OrderCreateForm(initial=initial_data)
    
    context = {
        'cart': cart,
        'form': form,
        'page_title': 'Finaliser ma Commande - Klyvo',
    }
    
    return render(request, 'orders/checkout.html', context)

def send_order_confirmation_email(order):
    """Envoyer un email de confirmation de commande"""
    subject = f'Confirmation de commande #{order.id} - Klyvo'
    message = f"""
    Bonjour {order.first_name},
    
    Votre commande #{order.id} a été créée avec succès !
    
    Détails de la commande :
    - Total : {order.total_price} DH
    - Date : {order.created.strftime('%d/%m/%Y à %H:%M')}
    
    Vous recevrez un appel de notre équipe pour confirmer les détails de livraison.
    
    Merci de votre confiance !
    
    L'équipe Klyvo
    """
    
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [order.email],
        fail_silently=True,
    )

@login_required
def order_tracking(request, order_id):
    """Suivi de commande"""
    order = get_object_or_404(
        Order, 
        id=order_id, 
        user=request.user
    )
    
    context = {
        'order': order,
        'page_title': f'Suivi Commande #{order.id} - Klyvo',
    }
    
    return render(request, 'orders/order_tracking.html', context)
