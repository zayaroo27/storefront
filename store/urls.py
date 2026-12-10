from django.urls import path
from . import views

urlpatterns = [
    path("products/",views.get_list),
    path("products/<int:id>/",views.product_details)
]
