from django.urls import path
from . import views

urlpatterns = [
    path('add/<int:product_pk>/', views.add_review, name='add_review'),
    path('edit/<int:review_pk>/', views.edit_review, name='edit_review'),
    path('delete/<int:review_pk>/', views.delete_review, name='delete_review'),
]
