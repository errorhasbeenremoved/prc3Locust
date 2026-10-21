from django.apps import AppConfig


class ShopConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "shop"
    verbose_name = "Зоомагазин 'Лапки и Хвостики'"

    def ready(self):
        from .persistent_metrics import orders_total