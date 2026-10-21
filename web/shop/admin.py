from django.contrib import admin
from .models import *


class OrderPositionInline(admin.TabularInline):
    model = OrderPosition
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'buyer_name', 'date_create', 'delivery_type']
    inlines = [OrderPositionInline]

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    pass

@admin.register(AnimalType)
class AnimalTypeAdmin(admin.ModelAdmin):
    pass

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    pass

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    pass

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    pass

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'is_available')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    pass