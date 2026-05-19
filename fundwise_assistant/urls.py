"""from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('fundwise.urls')),
]"""""

from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('fundwise.urls')),  # Handles /chat/ and /chatbot/
    path('', lambda request: redirect('chat/', permanent=False)),  # Redirect root to /chat/
]
