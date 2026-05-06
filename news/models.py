from django.db import models
from django.contrib.auth.models import User
from django.db.models import Avg


class Category(models.Model):
    CATEGORIES = [
        ('backend', 'Backend'),
        ('frontend', 'Frontend'),
        ('ai', 'AI'),
        ('cyber_security', 'Cyber Security'),
        ('cyber_sport', 'Cyber Sport'),
        ('game_dev', 'Game Development'),
    ]

    name = models.CharField(max_length=50, choices=CATEGORIES, unique=True, verbose_name='Имя')
    slug = models.SlugField(unique=True, verbose_name='Слаг (URL)')

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.get_name_display()



class Article(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Черновик'),
        ('pending', 'На модерации'),
        ('published', 'Опубликовано'),
        ('rejected', 'Отклонено'),
    ]

    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='articles/', null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='articles', verbose_name='Автор')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='articles', verbose_name='Категория')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft', verbose_name='Статус')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    published_at = models.DateTimeField(null=True, blank=True, verbose_name='Дата публикации')

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_rating(self):
        ratings = self.ratings.all()

        if ratings.count() == 0:
            return 0

        sum_scores = 0
        count = 0
        for r in ratings:
            sum_scores = sum_scores + r.score
            count = count + 1
            
        average = sum_scores / count
        return round(average, 1)


    def get_rating_count(self):
        return self.ratings.count()
    
    def is_popular(self):
        return self.get_rating() >= 4



class Rating(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='ratings')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings')
    score = models.IntegerField(choices=[(i, i) for i in range(1, 6)], verbose_name='Оценка')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['article', 'user']
        verbose_name = 'Оценка'
        verbose_name_plural = 'Оценки'
    
    def __str__(self):
        return f'{self.user.username} - {self.article.title}: {self.score}'



class Bookmark(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='bookmarks')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookmarks')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['article', 'user']
        verbose_name = 'Закладка'
        verbose_name_plural = 'Закладки'
    
    def __str__(self):
        return f'{self.user.username} - {self.article.title}'



class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('user', 'Пользователь'),
        ('admin', 'Администратор'),
        ('superadmin', 'Супер Администратор'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user', verbose_name='Роль')
    is_banned = models.BooleanField(default=False, verbose_name='Забанен')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Аватар')
    bio = models.TextField(blank=True, verbose_name='О себе')
    
    class Meta:
        verbose_name = 'Профиль пользователя'
        verbose_name_plural = 'Профили пользователей'
    
    def __str__(self):
        return f'{self.user.username} - {self.get_role_display()}'
    
    def is_admin(self):
        if self.user.is_superuser:
            return True
        return self.role in ['admin', 'superadmin']


    def is_superadmin(self):
        if self.user.is_superuser:
            return True
        return self.role == 'superadmin'

    def get_role_name(self):
        if self.user.is_superuser:
            return "Супер Администратор"
        return self.get_role_display()

