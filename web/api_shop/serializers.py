from rest_framework import serializers
from shop.models import Category, Brand, Product, Order, OrderPosition, Supplier, AnimalType, Tag, Review

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['name', 'description']

class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ['name', 'country']

class ProductSerializer(serializers.ModelSerializer):
    price = serializers.FloatField(label='Цена')

    class Meta:
        model = Product
        fields = [
            'name', 'description', 'price', 'weight', 
            'photo', 'create_date', 'is_available', 
            'category', 'brand', 'animal_type'
        ]

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = [
            'buyer_firstname', 'buyer_name', 'buyer_surname',
            'comment', 'delivery_address', 'delivery_type',
            'date_create', 'date_finish'
        ]

class OrderPositionSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderPosition
        fields = ['product', 'order', 'count', 'discount']

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = "__all__"

class AnimalTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnimalType
        fields = "__all__"

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = "__all__"

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = "__all__"

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"

class OrderPositionSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderPosition
        fields = "__all__"