from decimal import Decimal

from rest_framework import serializers

from store.models import Product,Collection

class CollectionSerializer(serializers.ModelSerializer):

    product_count=serializers.SerializerMethodField(method_name="cal_product_count")

    class Meta:
        model=Collection
        fields=['id','title','product_count']

    

    def cal_product_count(self,collection):
        return collection.product_set.count()
    


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=['id','title','price','price_with_tax','collection']
               
    price=serializers.DecimalField(max_digits=6,decimal_places=2,source='unit_price')
    price_with_tax=serializers.SerializerMethodField(method_name='calculate_tax')
    # collection = serializers.HyperlinkedRelatedField(
    #     queryset=Collection.objects.all(),
    #     view_name='collection-detail' 
    # )

    def calculate_tax(self,product):
        return product.unit_price* Decimal(1.1)

    def create(self, validated_data):
        product=Product(**validated_data)
        product.other=1
        product.save()

        return product
    # def update(self, instance, validated_data):
    #     return 

