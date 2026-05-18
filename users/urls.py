from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('ajax/check-username/', views.check_username, name='check_username'),
    path('profile/', views.profile_view, name='profile'),
    path('logout/', views.custom_logout, name='logout'),
]