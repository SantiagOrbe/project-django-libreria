from django.db import models

# Create your models here.

class Persona(models.Model):
    """Model definition for Persona."""

    full_name = models.CharField(("nombres"), max_length=50)
    pais = models.CharField(("nombres"), max_length=30)
    pasaporte = models.CharField(("nombres"), max_length=50)
    edad = models.IntegerField()
    apelativo = models.CharField(max_length=10)

    class Meta:
        """Meta definition for Persona."""

        verbose_name = 'Persona'
        verbose_name_plural = 'Personas'
        db_table = 'persona'
        unique_together = ['pais', 'apelativo']
        constraints = [
            models.CheckConstraint(condition=models.Q(edad__gte=18), name='edad_mayor_18')
        ]
        abstract = True

    def __str__(self):
        """Unicode representation of Persona."""
        return self.full_name

class Empleado(Persona):
    empleao = models.CharField(max_length=50)