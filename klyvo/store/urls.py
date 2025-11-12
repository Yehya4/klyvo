from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('produit/<slug:slug>/', views.product_detail, name='product_detail'),
    path('categorie/<slug:slug>/', views.category_detail, name='category_detail'),
    path('contact/', views.contact, name='contact'),
    path('recherche/', views.search, name='search'),
]
