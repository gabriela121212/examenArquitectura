from django.contrib import admin
from django.urls import path, include
from .views import inicio

urlpatterns = [
    path('', inicio, name='inicio'),
    path('admin/', admin.site.urls),
    path('catalogo/', include('catalogo.urls')),
    path('pedidos/', include('pedidos.urls')),
    path('promocion/', include('promocion.urls')),
]


