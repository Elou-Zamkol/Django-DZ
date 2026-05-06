from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Article, Category, Rating, Bookmark
from .forms import ArticleForm, RatingForm
from .views_auth import get_user_profile

def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    categories = Category.objects.all()
    
    if article.status != 'published':
        profile = get_user_profile(request.user)
        can_view = False
        
        if request.user.is_authenticated:
            if request.user == article.author or (profile and profile.is_admin()):
                can_view = True
        
        if not can_view:
            messages.error(request, 'Статья на модерации.')
            return redirect('article_list')

    user_rating = None
    is_bookmarked = False
    
    if request.user.is_authenticated:
        user_rating = Rating.objects.filter(article=article, user=request.user).first()
        is_bookmarked = Bookmark.objects.filter(article=article, user=request.user).exists()
    
    context = {
        'article': article,
        'categories': categories,
        'user_rating': user_rating,
        'is_bookmarked': is_bookmarked,
        'rating_form': RatingForm(),
    }
    return render(request, 'news/articles/article_detail.html', context)


@login_required
def article_create(request):
    profile = get_user_profile(request.user)
    
    if profile and profile.is_banned:
        messages.error(request, 'Вы забанены.')
        return redirect('article_list')
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user 
            
            if profile and profile.is_admin():
                article.status = 'published'
                article.published_at = timezone.now()
            else:
                article.status = 'pending'
            
            article.save() 
            return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm()
    
    context = {
        'form': form, 
        'categories': Category.objects.all(), 
        'title': 'Создать статью'
    }
    return render(request, 'news/articles/article_form.html', context)



@login_required
def article_edit(request, pk):
    article = get_object_or_404(Article, pk=pk)
    profile = get_user_profile(request.user)
    
    if profile and profile.is_banned:
        messages.error(request, 'Вы забанены.')
        return redirect('article_list')
    
    if request.user != article.author and not (profile and profile.is_admin()):
        messages.error(request, 'Нет прав.')
        return redirect('article_detail', pk=pk)
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            article = form.save(commit=False)
            if not (profile and profile.is_admin()):
                article.status = 'pending'
            
            article.save()
            messages.success(request, 'Обновлено.')
            return redirect('article_detail', pk=article.pk)
    else:
        form = ArticleForm(instance=article)
    
    context = {
        'form': form, 
        'categories': Category.objects.all(), 
        'title': 'Редактировать статью',
        'article': article
    }
    return render(request, 'news/articles/article_form.html', context)


@login_required
def article_delete(request, pk):
    article = get_object_or_404(Article, pk=pk)
    profile = get_user_profile(request.user)
    
    if request.user != article.author and not (profile and profile.is_admin()):
        messages.error(request, 'Нет прав.')
        return redirect('article_detail', pk=pk)
    
    if request.method == 'POST':
        article.delete()
        messages.success(request, 'Удалено.')
        return redirect('article_list')
    
    return redirect('article_detail', pk=pk)


@login_required
def rate_article(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        score = request.POST.get('score')
        if score:
            Rating.objects.update_or_create(
                article=article,
                user=request.user,
                defaults={'score': int(score)}
            )
    return redirect('article_detail', pk=pk)


@login_required
def toggle_bookmark(request, pk):
    article = get_object_or_404(Article, pk=pk)
    bookmark, created = Bookmark.objects.get_or_create(article=article, user=request.user)
    if not created:
        bookmark.delete()
    return redirect('article_detail', pk=pk)


@login_required
def favorites(request):
    from django.core.paginator import Paginator
    bookmarks = Bookmark.objects.filter(user=request.user).select_related('article')
    articles = [b.article for b in bookmarks]
    
    paginator = Paginator(articles, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    
    context = {
        'page_obj': page_obj,
        'categories': Category.objects.all(),
        'title': 'Избранное',
    }
    return render(request, 'news/articles/article_list.html', context)
