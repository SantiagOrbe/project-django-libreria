from django.db import models
from django.db.models.signals import post_save

from PIL import Image

from applications.autor.models import Autor
from .managers import LibroManager, CategoriaManager

# Create your models here.
class Categoria(models.Model):
    nombre = models.CharField(max_length=38)
    
    objects = CategoriaManager()

    def __str__(self):
        return self.nombre

class Libro(models.Model):
    categoria = models.ForeignKey(
        Categoria, 
        on_delete=models.CASCADE,
        related_name='categoria_libro'
    )
    autores = models.ManyToManyField(Autor)
    titulo = models.CharField(max_length=50)
    fecha = models.DateField('Fecha de lanzamiento', auto_now=False, auto_now_add=False)
    portada = models.ImageField(upload_to='portada')
    visitas = models.PositiveIntegerField()
    objects = LibroManager()
    stock = models.PositiveIntegerField(default=0)

    # class Meta: 
        

    def __str__(self):
        return self.titulo

def optimize_image(sender, instance, **kwargs):
    if instance.portada:
        portada = Image.open(instance.portada.path)
        portada.save(instance.portada.path, quality=20, optimize=True)


post_save.connect(optimize_image, sender=Libro)