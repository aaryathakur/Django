from django.contrib import admin
from django.urls import path, include
from . import views
import debug_toolbar

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('', include('authentication.urls')),  # Include authentication URLs at root
    path('__debug__/', include('debug_toolbar.urls')),  
]
