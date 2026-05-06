from django.urls import path
from . import views_display, views_actions, views_auth

urlpatterns = [
    # Display Views (Reading)
    path('', views_display.article_list, name='article_list'),
    path('search/', views_display.article_search, name='article_search'),
    path('popular/', views_display.popular_articles, name='popular_articles'),
    path('category/<slug:category_slug>/', views_display.category_articles, name='category_articles'),
    path('authors/', views_display.authors_list, name='authors_list'),
    path('author/<str:username>/', views_display.author_detail, name='author_detail'),
    
    # Action Views (Writing / Interaction)
    path('article/<int:pk>/', views_actions.article_detail, name='article_detail'),
    path('article/create/', views_actions.article_create, name='article_create'),
    path('article/<int:pk>/edit/', views_actions.article_edit, name='article_edit'),
    path('article/<int:pk>/delete/', views_actions.article_delete, name='article_delete'),
    path('article/<int:pk>/rate/', views_actions.rate_article, name='rate_article'),
    path('article/<int:pk>/bookmark/', views_actions.toggle_bookmark, name='toggle_bookmark'),
    path('favorites/', views_actions.favorites, name='favorites'),
    
    # Auth Views
    path('register/', views_auth.register, name='register'),
    path('login/', views_auth.user_login, name='login'),
    path('logout/', views_auth.user_logout, name='logout'),
    path('profile/', views_auth.profile, name='profile'),
]
