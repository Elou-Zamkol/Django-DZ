from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count, Q
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Article, Category, Vote
from .forms import ArticleForm


def article_list(request):
    articles = Article.objects.filter(is_published=True).select_related('author', 'category')
    
    category_slug = request.GET.get('category')
    if category_slug:
        articles = articles.filter(category__slug=category_slug)
    
    search_query = request.GET.get('q')
    if search_query:
        articles = articles.filter(
            Q(title__icontains=search_query) | 
            Q(content__icontains=search_query)
        )
    
    sort_by = request.GET.get('sort', 'newest')
    if sort_by == 'rating':
        articles = articles.order_by('-likes', 'dislikes', '-created_at')
    elif sort_by == 'popular':
        articles = articles.annotate(vote_count=Count('user_votes')).order_by('-vote_count', '-created_at')
    else:
        articles = articles.order_by('-created_at')
    
    categories = Category.objects.annotate(article_count=Count('articles', filter=Q(articles__is_published=True)))
    
    context = {
        'articles': articles,
        'categories': categories,
        'current_category': category_slug,
        'search_query': search_query,
        'sort_by': sort_by,
    }
    return render(request, 'news/article_list.html', context)


def article_detail(request, slug):
    article = get_object_or_404(Article.objects.select_related('author', 'category'), slug=slug, is_published=True)
    user_vote = None
    
    if request.user.is_authenticated:
        vote = article.user_votes.filter(user=request.user).first()
        if vote:
            user_vote = vote.vote_type
    
    context = {
        'article': article,
        'user_vote': user_vote,
    }
    return render(request, 'news/article_detail.html', context)


@login_required
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect('article_detail', slug=article.slug)
    else:
        form = ArticleForm()
    
    return render(request, 'news/article_form.html', {
        'form': form,
        'title': 'Новая статья',
        'action': 'Создать'
    })


@login_required
def article_edit(request, slug):
    article = get_object_or_404(Article, slug=slug, author=request.user)
    
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            return redirect('article_detail', slug=article.slug)
    else:
        form = ArticleForm(instance=article)
    
    return render(request, 'news/article_form.html', {
        'form': form,
        'title': 'Редактирование статьи',
        'action': 'Сохранить',
        'article': article
    })


@login_required
def article_delete(request, slug):
    article = get_object_or_404(Article, slug=slug, author=request.user)
    
    if request.method == 'POST':
        article.delete()
        return redirect('article_list')
    
    return render(request, 'news/article_confirm_delete.html', {'article': article})


@login_required
@require_POST
def vote_article(request, slug):
    article = get_object_or_404(Article, slug=slug)
    vote_type = request.POST.get('vote_type')
    
    if vote_type not in ['like', 'dislike']:
        return JsonResponse({'error': 'Invalid vote type'}, status=400)
    
    existing_vote = article.user_votes.filter(user=request.user).first()
    
    if existing_vote:
        if existing_vote.vote_type == vote_type:
            existing_vote.delete()
            if vote_type == 'like':
                article.likes = max(0, article.likes - 1)
            else:
                article.dislikes = max(0, article.dislikes - 1)
            article.save()
            return JsonResponse({
                'likes': article.likes,
                'dislikes': article.dislikes,
                'user_vote': None
            })
        else:
            if existing_vote.vote_type == 'like':
                article.likes = max(0, article.likes - 1)
                article.dislikes += 1
            else:
                article.dislikes = max(0, article.dislikes - 1)
                article.likes += 1
            existing_vote.vote_type = vote_type
            existing_vote.save()
            article.save()
            return JsonResponse({
                'likes': article.likes,
                'dislikes': article.dislikes,
                'user_vote': vote_type
            })
    else:
        Vote.objects.create(user=request.user, article=article, vote_type=vote_type)
        if vote_type == 'like':
            article.likes += 1
        else:
            article.dislikes += 1
        article.save()
        return JsonResponse({
            'likes': article.likes,
            'dislikes': article.dislikes,
            'user_vote': vote_type
        })


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('article_list')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/signup.html', {'form': form})
