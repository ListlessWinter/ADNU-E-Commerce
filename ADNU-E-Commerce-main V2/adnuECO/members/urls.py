from django.urls import path
from . import views

urlpatterns = [
    path('members/', views.members, name='members'),
    path('home_page/', views.home_page, name='home'),
    path('login_page/', views.login_page, name='login'),
    path('signup_page/', views.signup_page, name='signup'),
    path('product_page/', views.product_page, name='product'),
    path('store_page/', views.store_page, name='store'),
    path('cart_page/', views.cart_page, name='cart'),
]
