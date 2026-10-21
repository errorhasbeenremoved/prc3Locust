from prometheus_client import Gauge

from .models import Order, Product, Category, Brand
from django.contrib.auth.models import User


orders_total = Gauge(
    "zoostore_orders_total",
    "общее кол-во заказов"
)

products_total = Gauge(
    "zoostore_products_total",
    "Ообщее кол-во товаров"
)

users_total = Gauge(
    "zoostore_users_total",
    "общее кол-во юзеров"
)

categories_total = Gauge(
    "zoostore_categories_total",
    "общее кол-во категорий"
)

brands_total = Gauge(
    "zoostore_brands_total",
    "общее кол-во брендов"
)

orders_total.set_function(lambda: Order.objects.count())

products_total.set_function(lambda: Product.objects.count())

users_total.set_function(lambda: User.objects.count())

categories_total.set_function(lambda: Category.objects.count())

brands_total.set_function(lambda: Brand.objects.count())