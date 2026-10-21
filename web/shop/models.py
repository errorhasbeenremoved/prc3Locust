from django.db import models

MAX_LENGTH = 255

class Category(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Наименование категории')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

class AnimalType(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Тип животного')
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Тип животного'
        verbose_name_plural = 'Типы животных'

class Brand(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Бренд')
    country = models.CharField(max_length=MAX_LENGTH, verbose_name='Страна производитель')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Бренд'
        verbose_name_plural = 'Бренды'

class Supplier(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Поставщик')
    contact = models.CharField(max_length=MAX_LENGTH, verbose_name='Контактные данные')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Поставщик'
        verbose_name_plural = 'Поставщики'

class Tag(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Тэг')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'

class Product(models.Model):
    name = models.CharField(max_length=MAX_LENGTH, verbose_name='Наименование товара')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    price = models.FloatField(verbose_name='Цена')
    weight = models.PositiveIntegerField(default=0, verbose_name='Вес (г)')
    photo = models.ImageField(upload_to='products/%Y/%m/%d', null=True, blank=True, verbose_name='Изображение')
    create_date = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    is_available = models.BooleanField(default=True, verbose_name='В наличии')

    category = models.ForeignKey(Category, on_delete=models.PROTECT, verbose_name='Категория')
    animal_type = models.ForeignKey(AnimalType, on_delete=models.SET_NULL, null=True, verbose_name='Для кого')
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, verbose_name='Бренд')
    tags = models.ManyToManyField(Tag, verbose_name='Тэги')

    def __str__(self):
        return f"{self.name} - {self.price} руб."

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

class Order(models.Model):
    SHOP = "SH"
    COURIER = "CR"
    PICKUPPOINT = "PP"
    TYPE_DELIVERY = [
        (SHOP, 'Вывоз из магазина'),
        (COURIER, 'Курьер'),
        (PICKUPPOINT, 'Пункт выдачи заказов'),
    ]

    buyer_firstname = models.CharField(max_length=MAX_LENGTH, verbose_name='Фамилия покупателя')
    buyer_name = models.CharField(max_length=MAX_LENGTH, verbose_name='Имя покупателя')
    buyer_surname = models.CharField(max_length=MAX_LENGTH, blank=True, null=True, verbose_name='Отчество покупателя')
    comment = models.CharField(max_length=MAX_LENGTH, blank=True, null=True, verbose_name='Комментарий к заказу')
    delivery_address = models.CharField(max_length=MAX_LENGTH, verbose_name='Адрес доставки')
    delivery_type = models.CharField(max_length=2, choices=TYPE_DELIVERY, default=SHOP, verbose_name='Способ доставки')
    date_create = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания заказа')
    date_finish = models.DateTimeField(null=True, blank=True, verbose_name='Дата завершения заказа')
    
    products = models.ManyToManyField(Product, through='OrderPosition', verbose_name='Товар')

    def __str__(self):
        return f'#{self.pk} - {self.buyer_firstname} {self.buyer_name} ({self.date_create})'
    
    def total_amount(self):
        return sum(item.total_price() for item in self.items.all())

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

class OrderPosition(models.Model):
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name='Продукт')
    order = models.ForeignKey(Order, related_name='items', on_delete=models.PROTECT, verbose_name='Заказ')
    count = models.PositiveIntegerField(default=1, verbose_name='Количество продукта')
    discount = models.PositiveIntegerField(default=0, verbose_name='Скидка на позицию')

    def __str__(self):
        return f'{self.order.pk} {self.product.name} ({self.order.buyer_firstname} {self.order.buyer_name})'
    
    def total_price(self):
        return self.product.price * self.count
    
    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказов'

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='Товар')
    author = models.CharField(max_length=MAX_LENGTH, verbose_name='Автор')
    text = models.TextField(verbose_name='Текст отзыва')
    rating = models.IntegerField(default=5, verbose_name='Оценка')

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'