from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages
from django.urls import reverse
from .models import Product, Category

def home(request):
    """Vue de la page d'accueil"""
    # Récupérer les produits vedettes - CORRECTION ICI
    featured_products = Product.objects.filter(
        is_active=True,  # Changé de 'available=True' à 'is_active=True'
        is_featured=True
    )[:8]
    
    # Récupérer les catégories principales - CORRECTION ICI  
    categories = Category.objects.filter(
        is_active=True  # Changé de 'available=True' à 'is_active=True'
    )[:6]
    
    # Récupérer les nouveaux produits - CORRECTION ICI
    new_products = Product.objects.filter(
        is_active=True  # Changé de 'available=True' à 'is_active=True'
    ).order_by('-created_at')[:4]
    
    context = {
        'featured_products': featured_products,
        'categories': categories,
        'new_products': new_products,
        'page_title': 'Accueil - Klyvo',
    }
    
    return render(request, 'home.html', context)

def product_list(request):
    """Vue de la liste des produits"""
    # Récupérer les paramètres de requête
    category_slug = request.GET.get('category')
    search_query = request.GET.get('q')
    sort_by = request.GET.get('sort', 'name')
    
    # Base queryset - CORRECTION ICI
    products = Product.objects.filter(is_active=True)  # Changé de 'available=True'
    
    # Filtrage par catégorie
    category = None
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug, is_active=True)
        products = products.filter(category=category)
    
    # Recherche
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(category__name__icontains=search_query)
        )
    
    # Tri
    valid_sorts = ['name', '-name', 'price', '-price', '-created_at', 'popularity']
    if sort_by in valid_sorts:
        if sort_by == 'popularity':
            products = products.order_by('-is_featured', '-created_at')
        else:
            products = products.order_by(sort_by)
    
    # Pagination
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Récupérer toutes les catégories pour la navigation - CORRECTION ICI
    categories = Category.objects.filter(is_active=True)
    
    # Construire les paramètres d'URL pour la pagination
    url_params = ''
    if category_slug:
        url_params += f'&category={category_slug}'
    if search_query:
        url_params += f'&q={search_query}'
    if sort_by != 'name':
        url_params += f'&sort={sort_by}'
    
    context = {
        'page_obj': page_obj,
        'category': category,
        'categories': categories,
        'search_query': search_query,
        'sort_by': sort_by,
        'url_params': url_params,
        'total_products_count': Product.objects.filter(is_active=True).count(),
    }
    
    return render(request, 'store/product_list.html', context)

def product_detail(request, slug):
    """Vue détail d'un produit"""
    product = get_object_or_404(Product, slug=slug, is_active=True)  # CORRECTION ICI
    
    # Produits similaires - CORRECTION ICI
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True  # Changé de 'available=True'
    ).exclude(id=product.id)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    
    return render(request, 'store/product_detail.html', context)

def category_detail(request, slug):
    """Vue détail d'une catégorie"""
    category = get_object_or_404(Category, slug=slug, is_active=True)  # CORRECTION ICI
    
    # Rediriger vers la liste des produits avec le filtre catégorie
    return redirect(f"{reverse('store:product_list')}?category={category.slug}")

def contact(request):
    """Vue page de contact"""
    if request.method == 'POST':
        # Traitement du formulaire de contact
        nom = request.POST.get('nom')
        email = request.POST.get('email')
        telephone = request.POST.get('telephone')
        sujet = request.POST.get('sujet')
        message = request.POST.get('message')
        
        # Ici vous pouvez traiter les données (envoyer email, sauvegarder en DB, etc.)
        # Pour l'instant, on affiche juste un message de succès
        
        messages.success(request, 'Votre message a été envoyé avec succès ! Nous vous répondrons rapidement.')
        return redirect('store:contact')
    
    return render(request, 'store/contact.html')

def search(request):
    """Vue de recherche"""
    query = request.GET.get('q')
    
    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query),
            is_active=True  # CORRECTION ICI
        )
    else:
        products = Product.objects.none()
    
    context = {
        'products': products,
        'query': query,
    }
    
    return render(request, 'store/search_results.html', context)
