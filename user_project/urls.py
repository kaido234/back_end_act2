# user_project/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Point the base path /api/ to the application urls
    path('api/', include('user_api.urls')),
]