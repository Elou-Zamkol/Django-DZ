from django.db import models
from django.contrib.auth.models import User


class Movie(models.Model):
    STATUS_CHOICES = [
        ('want_to_watch', 'Хочу посмотреть'),
        ('watching', 'Смотрю'),
        ('watched', 'Посмотрел'),
    ]

    title = models.CharField(max_length=200, verbose_name='Название фильма')
    genre = models.CharField(max_length=100, verbose_name='Жанр')
    year = models.PositiveIntegerField(verbose_name='Год выпуска')
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='want_to_watch',
        verbose_name='Статус'
    )
    rating = models.PositiveIntegerField(
        choices=[(i, i) for i in range(1, 11)],
        blank=True,
        null=True,
        verbose_name='Оценка'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата добавления')
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='movies',
        verbose_name='Пользователь'
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Фильм'
        verbose_name_plural = 'Фильмы'

    def __str__(self):
        return f'{self.title} ({self.year})'
