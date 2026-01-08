from django.urls import path
from .views import promocion

urlpatterns = [
    path('', promocion, name='promocion'),
]
