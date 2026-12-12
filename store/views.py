from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer

@api_view(['GET','POST'])
def product_list(request):
     if request.method=='GET':
          product=Product.objects.select_related('collection').all()
          serializer=ProductSerializer(product,many=True,context={'request': request})
          return Response(serializer.data) 
     elif request.method=='POST':
          serializer=ProductSerializer(data=request.data)
          serializer.is_valid(raise_exception=True)
          serializer.save()
          return Response(serializer.data,status.HTTP_201_CREATED)

@api_view(['GET',"PUT",'DELETE'])
def product_details(request,id):
     product=get_object_or_404(Product,pk=id)
     if request.method=='GET':
          serializer=ProductSerializer(product,context={'request': request})
          return Response(serializer.data)
     elif request.method=='PUT':
          serializer=ProductSerializer(product,data=request.data,context={'request': request})
          serializer.is_valid(raise_exception=True)
          serializer.save()
          return Response(serializer.data)
     elif request.method=='DELETE':
          if product.orderitem_set.count()>0:
               return Response({'error':'Product cannot be deleted because it is associated with an order item'},status=status.HTTP_405_METHOD_NOT_ALLOWED)
          product.delete()
          return Response(status=status.HTTP_204_NO_CONTENT)
@api_view()
def collection_details(request,pk):
     return Response(pk)
