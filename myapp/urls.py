from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('collections/', views.collections_view, name='collections'),
    path('customer/<int:customer_id>/orders/', views.customer_orders, name='customer_orders'),
    path('cart/<int:cart_id>/', views.cart_view, name='cart'),
    path('liked/<int:user_id>/', views.liked_items_view, name='liked_items'),
]