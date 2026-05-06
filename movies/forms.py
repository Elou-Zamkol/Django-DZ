from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Movie


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Имя пользователя'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Пароль'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Подтвердите пароль'})


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'genre', 'year', 'status', 'rating']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Введите название фильма'}),
            'genre': forms.TextInput(attrs={'placeholder': 'Например: Драма, Комедия, Экшн'}),
            'year': forms.NumberInput(attrs={'placeholder': '2024', 'min': 1900, 'max': 2030}),
            'status': forms.Select(),
            'rating': forms.Select(),
        }
        labels = {
            'title': 'Название фильма',
            'genre': 'Жанр',
            'year': 'Год выпуска',
            'status': 'Статус просмотра',
            'rating': 'Ваша оценка',
        }
