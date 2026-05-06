from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import UserProfile, Category
from .forms import RegisterForm, UserProfileForm
from django.contrib.auth.models import User



def get_user_profile(user):
    if user.is_authenticated:
        profile, created = UserProfile.objects.get_or_create(user=user)
        return profile
    
    return None



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user, role='user')
            return redirect('login')
    else:
        form = RegisterForm()
    
    categories = Category.objects.all()
    return render(request, 'news/auth/register.html', {'form': form, 'categories': categories})



def user_login(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        
        if user is not None:
            profile = get_user_profile(user)

            if profile and profile.is_banned:
                messages.error(request, 'Бан.')
                return redirect('login')
            
            login(request, user)
            return redirect('article_list')

        else:
            messages.error(request, 'Ошибка входа.')

    
    categories = Category.objects.all()
    return render(request, 'news/auth/login.html', {'categories': categories})



def user_logout(request):
    logout(request)
    return redirect('article_list')


@login_required
def profile(request):
    profile = get_user_profile(request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)
    
    user_articles = request.user.articles.all()
    categories = Category.objects.all()
    
    context = {
        'form': form,
        'profile': profile,
        'articles': user_articles,
        'categories': categories,
    }
    return render(request, 'news/auth/profile.html', context)
