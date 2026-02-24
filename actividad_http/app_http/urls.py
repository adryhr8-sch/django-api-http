from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('api/productos/', views.api_productos),
    path('api/csrf/', views.obtener_csrf_token)
]