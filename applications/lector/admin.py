from django.contrib import admin

from .models import Prestamo, Lector
# Register your models here.

admin.site.register(Prestamo)
admin.site.register(Lector)