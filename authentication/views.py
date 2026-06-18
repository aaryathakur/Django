"""
Authentication Views - Handles user login, registration, and logout
"""

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm


def register(request):
    """
    User Registration View
    
    GET: Display registration form
    POST: Process registration form and create new user
    
    Validation happens in RegisterForm:
    - Username: max 150 chars, alphanumeric + @/./+/-/_
    - Email: must be valid format
    - Password: min 8 chars, matches password2, passes Django validators
    - Password1 & Password2: must match
    
    Redirects to login on success
    """
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully! Please log in.")
            return redirect("login")
        else:
            # Errors are displayed automatically in template via form.errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = RegisterForm()
    
    return render(request, "authentication/register.html", {"form": form})


def login_view(request):
    """
    User Login View
    
    GET: Display login form
    POST: Authenticate user and create session
    
    Creates session cookie for authenticated users
    Redirects to home on success
    """
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password")
    else:
        form = LoginForm()
    
    return render(request, "authentication/login.html", {"form": form})


def logout_view(request):
    """
    User Logout View
    
    Destroys user session and clears authentication
    Redirects to home page
    """
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect("home")
