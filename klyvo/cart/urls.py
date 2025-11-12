from django.urls import path
from . import views

app_name = 'cart'

urlpatterns = [
    path('', views.cart_detail, name='cart_detail'),
    path('ajouter/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('retirer/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('modifier/<int:product_id>/', views.update_cart, name='update_cart'),
    path('vider/', views.clear_cart, name='clear_cart'),
    path('ajax/', views.cart_ajax, name='cart_ajax'),
]
