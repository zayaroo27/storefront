from django.shortcuts import render
from django.http import HttpResponse
from django.core.exceptions import ObjectDoesNotExist
from django.db.models import Q
from store.models import Product

# Create your views here.

def calculate():
    x=1
    y=2
    return x
def say_hello(request):
    products=Product.objects.filter(Q(inventory__lt=10)| Q( unit_price__lt=20))
    print(products)
    return render(request,'hello.html',{'name':'Zayar','products':list(products)})

