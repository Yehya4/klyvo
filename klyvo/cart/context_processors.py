from .views import get_cart

def cart(request):
    """Contexte global du panier"""
    try:
        cart = get_cart(request)
        return {
            'cart': cart,
            'cart_total_items': cart.total_items,
            'cart_total_price': cart.total_price,
        }
    except:
        return {
            'cart': None,
            'cart_total_items': 0,
            'cart_total_price': 0,
        }
