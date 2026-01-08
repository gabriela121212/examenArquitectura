from django.db import models
from catalogo.models import Producto

class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    lugar = models.CharField(max_length=100)
    fecha = models.DateField()

    def __str__(self):
        return self.nombre


class ProductoDestacado(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    descripcion = models.TextField()
    
    def __str__(self):
        return self.producto.nombre
