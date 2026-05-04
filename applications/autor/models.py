from django.db import models

from applications.autor.managers import AutorManager

# Create your models here.

class Persona (models.Model):
    nombres = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50)
    nacionalidad = models.CharField(max_length=30)
    edad = models.PositiveIntegerField(default=0)

    objects = AutorManager()
    
    def __str__(self):
        return self.nombres + '-' + self.apellidos
    
    class Meta:
        abstract = True

class Autor(Persona):
    objects = AutorManager()
    seudonimo = models.CharField('seudonimo', max_length=50, blank=True)

    class Meta:
        verbose_name = 'Autor'
        verbose_name_plural = 'Autores'
