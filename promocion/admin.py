from django.contrib import admin
from .models import Evento, ProductoDestacado

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'lugar', 'fecha')
    search_fields = ('nombre',)

@admin.register(ProductoDestacado)
class ProductoDestacadoAdmin(admin.ModelAdmin):
    list_display = ('producto', 'descripcion')
