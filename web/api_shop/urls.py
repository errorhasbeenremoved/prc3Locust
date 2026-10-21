from django.urls import path, include
from rest_framework import routers
from .views import *

router = routers.DefaultRouter()

router.register('products', ProductViewSet, basename='products')
router.register('orders', OrderViewSet, basename='orders')
router.register('categories', CategoryViewSet, basename='categories')
router.register('brands', BrandViewSet, basename='brands')
router.register('animals', AnimalTypeViewSet, basename='animals')
router.register('suppliers', SupplierViewSet, basename='suppliers')
router.register('tags', TagViewSet, basename='tags')
router.register('reviews', ReviewViewSet, basename='reviews')
router.register('order-positions', OrderPositionViewSet, basename='order-positions')

urlpatterns = [
    path('', include(router.urls)),
]