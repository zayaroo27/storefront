from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view()
def get_list(request):
     return Response("Hey")

@api_view()
def product_details(request,id):
     return Response(id)
