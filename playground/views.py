from django.db import transaction
from django.db.models.aggregates import Count
from django.db.models.functions import Concat
from django.shortcuts import render
from django.http import HttpResponse
from django.core.exceptions import ObjectDoesNotExist
from django.db.models import Q,F, Func, Value
from store.models import OrderItem, Product,Collection,Customer,Order
from django.contrib.contenttypes.models import ContentType
from store.models import Product
from tag.models import TaggedItem,TaggedItemManager

# Create your views here.

def say_hello(request):
    # queryset=Order.objects.select_related('customer').prefetch_related('orderitem_set__product').order_by('-placed_at')[:5]
    # cont=Order.objects.aggregate(Count('id'))
    # queryset1=Customer.objects.annotate(
    #     full_name=Func(F('first_name'), Value(' '), F('last_name'), function='CONCAT')
    # )
    # queryset2=Customer.objects.annotate(
    #     full_name=Concat('first_name',Value(' '),'last_name')
    # )
    # print(cont)
    with transaction.atomic():
        order=Order()
        order.customer_id=1
        order.save()

        item=OrderItem()
        item.order=order
        item.product_id=1
        item.quantity=1
        item.unit_price=20
        item.save()
    query_set=TaggedItem.objects.get_tag_for(Product,1)

    return render(request,'hello.html',{'name':'Zayar','orders':list(query_set)})
