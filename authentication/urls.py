"""
Authentication URL Configuration

Maps URLs to authentication views:
- /register/ → User registration
- /login/ → User login
- /logout/ → User logout
"""

from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
