from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('laptop', 'Ноутбуки'),
        ('phone', 'Смартфоны'),
        ('audio', 'Аудио'),
        ('gaming', 'Игры и консоли'),
        ('photo', 'Фото и видео'),
        ('smart_home', 'Умный дом'),
        ('accessories', 'Аксессуары'),
        ('other', 'Другое'),
    ]

    name = models.CharField(max_length=200, verbose_name='Название')
    brand = models.CharField(max_length=100, verbose_name='Бренд', default='')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other', verbose_name='Категория')
    description = models.TextField(verbose_name='Описание')
    price = models.DecimalField(max_digits=10, decimal_places=0, verbose_name='Цена', default=0)
    specs = models.JSONField(default=dict, verbose_name='Характеристики')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.brand} {self.name}"
