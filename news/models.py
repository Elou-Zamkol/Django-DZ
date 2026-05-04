from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from pytils.translit import slugify as pytils_slugify


class Category(models.Model):
    name = models.CharField('Название', max_length=100, unique=True)
    slug = models.SlugField('Slug', unique=True, blank=True)
    color = models.CharField('Цвет', max_length=7, default='#6c757d', 
                            help_text='Hex цвет для бейджа, например: #28a745')
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = pytils_slugify(self.name)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField('Заголовок', max_length=255)
    slug = models.SlugField('Slug', unique=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор',
                               related_name='articles')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True,
                                 verbose_name='Категория', related_name='articles')
    image = models.ImageField('Изображение', upload_to='articles/', blank=True, null=True)
    content = models.TextField('Содержание')
    preview_text = models.TextField('Текст превью', blank=True, 
                                   help_text='Если не указан, будет взят начало статьи')
    likes = models.PositiveIntegerField('Лайки', default=0)
    dislikes = models.PositiveIntegerField('Дизлайки', default=0)
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)
    is_published = models.BooleanField('Опубликовано', default=True)

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_preview(self):
        if self.preview_text:
            return self.preview_text
        return self.content[:300] + '...' if len(self.content) > 300 else self.content

    def get_rating(self):
        return self.likes - self.dislikes
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = pytils_slugify(self.title)
            slug = base_slug
            counter = 1
            while Article.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)


class Vote(models.Model):
    VOTE_CHOICES = [
        ('like', 'Like'),
        ('dislike', 'Dislike'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='votes')
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='user_votes')
    vote_type = models.CharField('Тип голоса', max_length=7, choices=VOTE_CHOICES)
    created_at = models.DateTimeField('Создано', auto_now_add=True)

    class Meta:
        verbose_name = 'Голос'
        verbose_name_plural = 'Голоса'
        unique_together = ['user', 'article']

    def __str__(self):
        return f'{self.user} - {self.vote_type} - {self.article.title[:30]}'
