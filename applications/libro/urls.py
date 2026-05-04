from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path(
        'libros/', 
        views.ListaLibros.as_view(), 
        name='libros_lista'
    ),
    path(
        'libros-2/', 
        views.ListaLibros2.as_view(), 
        name='libros_lista2'
    ),
    path(
        'libro-detalle/<pk>', 
        views.LibroDetailView.as_view(), 
        name='libro_detalle'
    ),
    path(
        'libro-trg/', 
        views.ListaLibrosTrg.as_view(), 
        name='libro_trg'
    ),
]
