from django.contrib import admin

from applications.home.models import Persona, Empleado

# Register your models here.
admin.site.register(Persona)
admin.site.register(Empleado)