import datetime

from django.db import models
from django.db.models import Avg, Count 

class PrestamoManager(models.Manager): 
    # managers para el modelo autor

    def libros_promedios_edades(self):
        resultado = self.filter(
            libro__id = '3'
        ).aggregate(
            promedio_edad = Avg('lector__edad')
        )
        return resultado

    def num_libros_prestados(self):
        resultado = self.annotate(
            num_prestados = Count('libro')
        ).distinct()