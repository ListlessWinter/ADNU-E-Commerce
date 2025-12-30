from django.http import HttpResponse
from django.template import loader

from django.shortcuts import render
from .models import *

# Create your views here.
def members(request):
    template = loader.get_template('index.html')
    return HttpResponse(template.render())

def home_page(request):
    template = loader.get_template('home_page.html')
    return HttpResponse(template.render())

def login_page(request):
    template = loader.get_template('login_page.html')
    return HttpResponse(template.render())

def signup_page(request):
    template = loader.get_template('signup_page.html')
    return HttpResponse(template.render())

def product_page(request):
    template = loader.get_template('product_page.html')
    return HttpResponse(template.render())

def store_page(request):
    template = loader.get_template('store_page.html')
    return HttpResponse(template.render())

def cart_page(request):
    template = loader.get_template('cart_page.html')
    return HttpResponse(template.render())
