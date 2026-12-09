from django.contrib import admin
from django.db.models.aggregates import Count
from  . import models
from django.urls import reverse
from django.utils.html import format_html
@admin.register(models.Product)

class InventoryFIlter(admin.SimpleListFilter):
    title="inventory"
    parameter_name="inventory"
    def lookups(self, request, model_admin):
        return [
            ('<10','LOW')
        ]
    
class ProductAdmin(admin.ModelAdmin):
    list_display=["title","unit_price","inventory_status","collection_title"]
    list_editable=["unit_price"]
    list_per_page=15
    list_filter=["collection"]
    list_select_related=["collection"]
    def collection_title(self,product):
        return product.collection.title
    @admin.display(ordering="inventory")
    def inventory_status(self,product):
        if product.inventory <10:
            return "Low"
        return "OK"

@admin.register(models.Collection)
class CollectionAdmin(admin.ModelAdmin):
    list_display=["title","products_count"]

    @admin.display(ordering='products_count')
    def products_count(self, collection):
        url = reverse('admin:store_product_changelist')
        # URL ရဲ့အဆုံးမှာ ?collection__id=... လို့ ထည့်လိုက်တာပါ
        return format_html('<a href="{}?collection__id={}">{}</a>', url, collection.id, collection.products_count)

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(
            products_count=Count('product')
        )

@admin.register(models.Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display=["first_name","last_name","membership"]
    list_editable=["membership"]
    ordering=["first_name","last_name"]
    search_fields=["first_name__istartswith","last_name__istartswith"]

@admin.register(models.Order)
class OrderAdmin(admin.ModelAdmin):
    list_display=["id","placed_at","payment_status","customer"]
    
