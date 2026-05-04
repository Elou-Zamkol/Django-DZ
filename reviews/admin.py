from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'rating', 'created_at']
    search_fields = ['text', 'product__name', 'user__username']
    list_filter = ['rating', 'created_at']
    ordering = ['-created_at']
