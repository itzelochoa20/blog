from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, ListView
from .models import Publicacion
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy


# Create your views here.
class VistaInicio(ListView):
    model = Publicacion
    template_name = "inicio.html"
    context_object_name = "publicaciones"


class VistaDetallePublicacion(DetailView):
    model = Publicacion
    template_name = "publicacion_detalle.html"
    context_object_name = "publicacion"


class VistaCrearPublicacion(CreateView):  # nuevo
    model = Publicacion
    template_name = "publicacion_nueva.html"
    fields = ["titulo", "autor", "contenido"]


class VistaEditarPublicacion(UpdateView):  # nuevo
    model = Publicacion
    template_name = "publicacion_editar.html"
    fields = ["titulo", "contenido"]


class VistaEliminarPublicacion(DeleteView):  # nuevo
    model = Publicacion
    template_name = "publicacion_eliminar.html"
    success_url = reverse_lazy("inicio")


class VistaCrearPublicacion(LoginRequiredMixin, CreateView):  # nuevo
    model = Publicacion
    template_name = "publicacion_nueva.html"
    fields = ["titulo", "contenido"]  # nuevo

    def form_valid(self, form):  # nuevo
        form.instance.autor = self.request.user
        return super().form_valid(form)


class VistaEditarPublicacion(LoginRequiredMixin, UpdateView):  # nuevo
    model = Publicacion
    template_name = "publicacion_editar.html"
    fields = ["titulo", "contenido"]


class VistaEliminarPublicacion(LoginRequiredMixin, DeleteView):  # nuevo
    model = Publicacion
    template_name = "publicacion_eliminar.html"
    success_url = reverse_lazy("inicio")
