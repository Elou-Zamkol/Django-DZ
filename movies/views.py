from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import logout, login
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, FormView, View
from django.contrib import messages


from .models import Movie
from .forms import MovieForm, RegisterForm


class CustomLogoutView(View):
    def get(self, request):
        logout(request)
        messages.success(request, 'Вы успешно вышли из системы.')
        return redirect('login')


class RegisterView(FormView):
    template_name = 'movies/register.html'
    form_class = RegisterForm
    success_url = reverse_lazy('movie_list')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        messages.success(self.request, 'Регистрация прошла успешно! Добро пожаловать!')
        return super().form_valid(form)


class MovieListView(LoginRequiredMixin, ListView):
    model = Movie
    template_name = 'movies/movie_list.html'
    context_object_name = 'movies'
    login_url = 'login'
    paginate_by = 12

    def get_queryset(self):
        queryset = Movie.objects.filter(user=self.request.user)
        
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        genre = self.request.GET.get('genre')
        if genre:
            queryset = queryset.filter(genre=genre)
        
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(title__icontains=search)
        
        return queryset.order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['status_choices'] = Movie.STATUS_CHOICES
        context['current_status'] = self.request.GET.get('status', '')
        context['current_genre'] = self.request.GET.get('genre', '')
        context['current_search'] = self.request.GET.get('search', '')
        
        user_movies = Movie.objects.filter(user=self.request.user)
        context['all_genres'] = user_movies.values_list('genre', flat=True).distinct()
        
        return context


class MovieCreateView(LoginRequiredMixin, CreateView):
    model = Movie
    form_class = MovieForm
    template_name = 'movies/movie_form.html'
    success_url = reverse_lazy('movie_list')
    login_url = 'login'

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, 'Фильм успешно добавлен!')
        return super().form_valid(form)


class MovieUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Movie
    form_class = MovieForm
    template_name = 'movies/movie_form.html'
    success_url = reverse_lazy('movie_list')
    login_url = 'login'

    def test_func(self):
        movie = self.get_object()
        return movie.user == self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Фильм успешно обновлён!')
        return super().form_valid(form)


class MovieDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Movie
    template_name = 'movies/movie_confirm_delete.html'
    success_url = reverse_lazy('movie_list')
    login_url = 'login'

    def test_func(self):
        movie = self.get_object()
        return movie.user == self.request.user

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Фильм удалён!')
        return super().delete(request, *args, **kwargs)
