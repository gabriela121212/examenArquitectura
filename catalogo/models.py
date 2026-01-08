from django.db import models

class Artesana(models.Model):
    nombre = models.CharField(max_length=100)
    comunidad = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    TIPO_CHOICES = [
        ('collar', 'Collar'),
        ('arete', 'Arete'),
        ('manilla', 'Manilla'),
        ('cartera', 'Cartera'),
    ]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    diseno = models.CharField(max_length=100)
    materiales = models.TextField()
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    stock = models.IntegerField()
    artesana = models.ForeignKey(Artesana, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre
