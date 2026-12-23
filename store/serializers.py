from decimal import Decimal

from rest_framework import serializers

from store.models import Cart, CartItem, Product,Collection,Review

class CollectionSerializer(serializers.ModelSerializer):

    product_count = serializers.IntegerField(read_only=True)

    class Meta:
        model=Collection
        fields=['id','title','product_count']

    


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields='__all__'
        # fields=['id','title','price','price_with_tax','collection']
               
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

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model=Review
        fields=['id','name','description','date']

    def create(self,validated_data):
        product_id=self.context['product_id']
        return Review.objects.create(product_id=product_id,**validated_data)


class SimpleProductSerializer(serializers.ModelSerializer):
    class Meta:
            model=Product
            fields=['id','title','price','price_with_tax','collection']
                   
    price=serializers.DecimalField(max_digits=6,decimal_places=2,source='unit_price')
    price_with_tax=serializers.SerializerMethodField(method_name='calculate_tax')
    def calculate_tax(self,product):
            return product.unit_price* Decimal(1.1)
class CartItemSerialiser(serializers.ModelSerializer):
    product=SimpleProductSerializer()
    class Meta:
        model=CartItem
        fields=['id','product','quantity']

class CartSerializer(serializers.ModelSerializer):
    id=serializers.UUIDField(read_only=True)
    items=CartItemSerialiser(many=True)
    class Meta:
        model=Cart
        fields=['id','items']