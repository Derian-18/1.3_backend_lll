from django.db import models

# Create your models here.
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    sku = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True)
    stock = models.PositiveIntegerField(default=0)
    categoria = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.nombre