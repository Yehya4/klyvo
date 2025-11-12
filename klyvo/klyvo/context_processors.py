from store.models import Category

def global_context(request):
    """Context processor global pour toutes les pages"""
    return {
        'categories': Category.objects.filter(is_active=True)[:6],
        'site_info': {
            'name': 'Klyvo',
            'tagline': 'Excellence & Innovation',
            'phone': '+212 522 123 456',
            'email': 'contact@klyvo.ma',
            'address': 'Casablanca, Maroc',
            'social': {
                'facebook': 'https://facebook.com/klyvo',
                'instagram': 'https://instagram.com/klyvo',
                'twitter': 'https://twitter.com/klyvo',
                'whatsapp': 'https://wa.me/212522123456'
            }
        }
    }
