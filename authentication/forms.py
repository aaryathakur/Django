from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django import forms


class RegisterForm(UserCreationForm):
    """
    Custom registration form extending Django's UserCreationForm
    
    Fields:
    - username: NO VALIDATION - any characters, any length
    - email: Valid email address
    - password1: Min 8 chars, validated against common patterns
    - password2: Must match password1
    """
    username = forms.CharField(
        max_length=None,  # No length limit
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        })
    )
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Username'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap styling to password fields
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})
        
        # Remove username validators (allow any characters)
        self.fields['username'].validators = []
        
        # Customize help text
        self.fields['username'].help_text = ""
        self.fields['password1'].help_text = "Min 8 characters. Can't be too similar to username. Can't be a common password."
        self.fields['password2'].help_text = "Re-enter your password to confirm"


class LoginForm(AuthenticationForm):
    """
    Custom login form extending Django's AuthenticationForm
    
    Fields:
    - username: Any username format
    - password: Any password (will be validated during login)
    """
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )
