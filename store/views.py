from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.db.models import Count
from rest_framework.decorators import api_view
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from .models import OrderItem, Product,Collection, Review
from .serializers import ProductSerializer,CollectionSerializer,ReviewSerializer


class ProductViewSet(ModelViewSet):
     queryset=Product.objects.all()
     serializer_class=ProductSerializer

     def destroy(self,request,*args,**kwargs):
          if OrderItem.objects.filter(product_id=kwargs['pk']).count()>0:
               return Response({'error':'Product cannot be deleted because it is associated with an order item'},status=status.HTTP_405_METHOD_NOT_ALLOWED)
          return super().destroy(request,*args,**kwargs)


class CollectionViewSet(ModelViewSet):
     queryset=Collection.objects.annotate(product_count=Count('product')).all()
     serializer_class=CollectionSerializer

     def destroy(self,request,*args,**kwargs):
          if Product.objects.filter(collection_id=kwargs['pk']).count()>0:
               return Response({'error':'Collection cannot be deleted because there is a prodouct related to it'})
          return super().destroy(request,*args,**kwargs)
     # def delete(self,request,pk):
     #      collection=get_object_or_404(Collection,pk=pk)
     #      if collection.product_set.count()>0:
     #           return Response({'error':'Collection cannot be deleted because there is a prodouct related to it'})
     #      collection.delete()
     #      return Response(status=status.HTTP_204_NO_CONTENT)

class ReviewViewSet(ModelViewSet):
     serializer_class=ReviewSerializer
     def get_queryset(self):
          return Review.objects.filter(product_id=self.kwargs['product_pk'])

     def get_serializer_context(self):
          return {'product_id':self.kwargs['product_pk']}
