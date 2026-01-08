from django.contrib import admin
from .models import Artesana, Producto

@admin.register(Artesana)
class ArtesanaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'comunidad')
    search_fields = ('nombre',)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'tipo', 'precio', 'stock', 'artesana')
    list_filter = ('tipo',)
    search_fields = ('nombre',)
