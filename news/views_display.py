from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q, Avg
from django.contrib.auth.models import User
from .models import Article, Category, Bookmark


def article_list(request):
    articles = Article.objects.filter(status='published').order_by('-created_at')
    categories = Category.objects.all()
    
    paginator = Paginator(articles, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'title': 'Все статьи',
    }
    return render(request, 'news/articles/article_list.html', context)


def article_search(request):
    query = request.GET.get('q', '')
    articles = Article.objects.filter(status='published')
    
    if query:
        articles = articles.filter(
            Q(title__icontains=query) | 
            Q(content__icontains=query)
        )
    
    categories = Category.objects.all()
    paginator = Paginator(articles, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'title': f'Результаты поиска: {query}',
        'query': query,
    }
    return render(request, 'news/articles/article_list.html', context)



def popular_articles(request):
    articles = Article.objects.filter(status='published').annotate(
        avg_rating=Avg('ratings__score')
    ).filter(avg_rating__gte=4.0).order_by('-avg_rating')
    
    categories = Category.objects.all()
    paginator = Paginator(articles, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'title': 'Популярное',
    }
    return render(request, 'news/articles/article_list.html', context)


def category_articles(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    articles = Article.objects.filter(status='published', category=category).order_by('-created_at')
    categories = Category.objects.all()
    
    paginator = Paginator(articles, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'current_category': category,
        'title': category.get_name_display(),
    }
    return render(request, 'news/articles/article_list.html', context)



def authors_list(request):
    authors = User.objects.filter(articles__status='published').distinct()
    categories = Category.objects.all()
    
    context = {
        'authors': authors,
        'categories': categories,
        'title': 'Авторы',
    }
    return render(request, 'news/articles/authors_list.html', context)


def author_detail(request, username):
    author = get_object_or_404(User, username=username)
    articles = Article.objects.filter(author=author, status='published').order_by('-created_at')
    categories = Category.objects.all()
    
    paginator = Paginator(articles, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'author': author,
        'page_obj': page_obj,
        'categories': categories,
        'title': f'Статьи {author.username}',
    }
    return render(request, 'news/articles/author_detail.html', context)
