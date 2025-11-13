# /Users/igorgorbunov/Documents/myfirstproject/myfirstproject/urls.py
from django.contrib import admin
from django.urls import path, include  # <-- Убедитесь, что 'include' здесь есть!

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main_app.urls')),  # <-- Эта строка должна быть ТОЧНО ТАКОЙ!
]
