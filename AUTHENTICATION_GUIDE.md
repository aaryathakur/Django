# Authentication System - Complete Guide

## 📁 Project Structure

```
storefront/
├── authentication/              ← NEW: Dedicated auth module
│   ├── __init__.py
│   ├── forms.py                 ← RegisterForm, LoginForm
│   ├── views.py                 ← register, login_view, logout_view
│   └── urls.py                  ← Auth URL patterns
│
├── storefront/
│   ├── settings.py              ← Password validators config
│   ├── urls.py                  ← Main URL router (includes auth/)
│   ├── views.py                 ← Only home() view now
│   └── forms.py                 ← Cleaned up (auth moved to authentication/)
│
├── templates/
│   ├── home.html                ← Updated with auth links
│   ├── authentication/
│   │   ├── login.html           ← Better styled form
│   │   └── register.html        ← Better styled form
│   ├── login.html               ← Old (can delete)
│   └── register.html            ← Old (can delete)
│
└── employees/
    ├── models.py
    ├── views.py
    └── ...
```

---

## 🔐 Where Validation Happens

### 1. **Username Validation** (Django User Model - Built-in)

**Location:** Django's internal `django.contrib.auth.models.User`

**Constraints:**
- **Max 150 characters**
- **Valid characters:** Letters, digits, and `@/./+/-/_` only
- **Uniqueness:** Must be unique (enforced at database level)

**Where enforced:**
- Form field validation
- Database model field definition
- Django admin interface

### 2. **Email Validation** (Custom in [authentication/forms.py](authentication/forms.py))

```python
email = forms.EmailField(required=True)
```

**Constraints:**
- Must be valid email format
- Required field

### 3. **Password Validation** ([storefront/settings.py](storefront/settings.py))

Located in `AUTH_PASSWORD_VALIDATORS` section:

```python
AUTH_PASSWORD_VALIDATORS = [
    # 1. Can't be too similar to personal info (username, email, etc)
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    
    # 2. Must be at least 8 characters
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    
    # 3. Can't be a commonly used password
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    
    # 4. Can't be entirely numeric
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
```

### 4. **Password Match Validation** (Built-in to `UserCreationForm`)

**Location:** `UserCreationForm.clean()` method (Django built-in)

**Error message:** "The two password fields didn't match."

Compares `password1` and `password2` fields automatically.

---

## 🔄 Authentication Flow

### **Registration Flow:**
```
1. User visits /auth/register/
   ↓
2. GET: Show RegisterForm with fields:
   - username (150 chars max, alphanumeric + @/./+/-/_)
   - email (valid email format)
   - password1 (min 8 chars, not similar to personal info, etc)
   - password2 (must match password1)
   ↓
3. User submits form (POST)
   ↓
4. Validations run (in this order):
   a) Username: length, character set, uniqueness
   b) Email: format, uniqueness (if configured)
   c) Password1: length, similarity to username/email, common password check, numeric check
   d) Password2: must match password1
   ↓
5. If all valid → User created in database
   ↓
6. Redirect to /auth/login/
```

### **Login Flow:**
```
1. User visits /auth/login/
   ↓
2. GET: Show LoginForm with fields:
   - username
   - password
   ↓
3. User submits form (POST)
   ↓
4. Validation:
   a) Check username exists
   b) Check password is correct
   ↓
5. If valid → Create session/cookie
   ↓
6. Redirect to home page
   User now shows in templates as {{ user.is_authenticated }} = True
```

### **Logout Flow:**
```
1. User clicks Logout button (link to /auth/logout/)
   ↓
2. Destroy session/cookie
   ↓
3. Redirect to home page
   User now shows in templates as {{ user.is_authenticated }} = False
```

---

## 📄 Key Files Reference

| File | Purpose | Key Validators |
|------|---------|----------------|
| `authentication/forms.py` | Form definitions | Email format, password match |
| `authentication/views.py` | Business logic | Creates users, manages sessions |
| `storefront/settings.py` | Django config | Password complexity (4 validators) |
| `authentication/urls.py` | URL routing | Maps URLs to views |
| `templates/authentication/register.html` | Registration UI | Displays form errors |
| `templates/authentication/login.html` | Login UI | Displays form errors |

---

## ✅ Customizing Validators

### Example 1: Change minimum password length to 6

**Edit** [storefront/settings.py](storefront/settings.py):

```python
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {
            'min_length': 6,  # Changed from 8
        }
    },
    # ... other validators
]
```

### Example 2: Remove "common password" check

**Edit** [storefront/settings.py](storefront/settings.py):

```python
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    # Remove the CommonPasswordValidator line
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
```

### Example 3: Allow special characters in username

⚠️ This requires a custom `User` model - Django's built-in User model is limited to `@/./+/-/_`

---

## 🧪 Testing the System

```bash
# Migrate database (creates User table)
python manage.py migrate

# Start development server
python manage.py runserver

# Test URLs:
# - http://localhost:8000/auth/register/
# - http://localhost:8000/auth/login/
# - http://localhost:8000/auth/logout/
```

---

## 🎯 How Validation Errors Display

When form validation fails, errors appear in the template:

```html
{% if form.username.errors %}
    <div class="alert alert-danger">
        {% for error in form.username.errors %}
            {{ error }}  ← Shows "username already exists", "invalid characters", etc
        {% endfor %}
    </div>
{% endif %}
```

See `templates/authentication/register.html` for example implementation.

---

## 🔒 Security Notes

1. **Passwords are hashed** - Stored as bcrypt, not plain text
2. **CSRF Protection** - `{% csrf_token %}` in all forms
3. **Session Cookies** - Secure, httponly cookies (in production)
4. **Password Validators** - Prevent weak passwords
5. **SQL Injection** - Django ORM prevents this automatically

