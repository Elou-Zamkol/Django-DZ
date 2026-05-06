from django.contrib import admin
from django.contrib.auth.views import LoginView
from django.urls import path, include
from movies.views import CustomLogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('movies.urls')),
    path('login/', LoginView.as_view(template_name='movies/login.html'), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
]
