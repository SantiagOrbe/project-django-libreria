from datetime import date

from django.shortcuts import render
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from django.views.generic.edit import FormView

from applications.lector.forms import MultiplePrestamoForm, PrestamoForm
from applications.lector.models import Prestamo

# Create your views here.

class RegistrarPrestamo(FormView):
    template_name = "lector/add_prestamo.html"
    form_class = PrestamoForm
    success_url = reverse_lazy('prestamo_add')

    def form_valid(self, form):

        Prestamo.objects.create(
            lector=form.cleaned_data['lector'],
            libro=form.cleaned_data['libro'],
            fecha_prestamo = date.today(),
            devuelto = False
        )
        libro=form.cleaned_data['libro']
        libro.stock = libro.stock - 1
        libro.save()


        return super(RegistrarPrestamo, self).form_valid(form)



class AddPrestamo(FormView):
    template_name = "lector/add_prestamo.html"
    form_class = PrestamoForm
    success_url = reverse_lazy('prestamo_add')

    def form_valid(self, form):

        obj, created = Prestamo.objects.get_or_create(
            lector = form.cleaned_data['lector'],
            libro=form.cleaned_data['libro'],
            devuelto = False,
            defaults={
                'fecha_prestamo': date.today()
            }
        )

        if created:
            return super(AddPrestamo, self).form_valid(form)
        else:
            return HttpResponseRedirect('/')
        



class AddMultiplePrestamo(FormView):
    template_name = "lector/add_multiple_prestamo.html"
    form_class = MultiplePrestamoForm
    success_url = reverse_lazy('prestamo_add')

    def form_valid(self, form):
        lista_prestamos = []

        lector = form.cleaned_data['lector']
        libros = form.cleaned_data['libros']

        prestamo = []
        for l in libros:
            p = Prestamo(
                lector=form.cleaned_data['lector'],
                libro=l,
                fecha_prestamo = date.today(),
                devuelto = False
            )
            lista_prestamos.append(p)

        if lista_prestamos:
            Prestamo.objects.bulk_create(lista_prestamos)
        
        return super(AddMultiplePrestamo, self).form_valid(form)

