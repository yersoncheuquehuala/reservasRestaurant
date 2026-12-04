from django.shortcuts import render
from rest_framework import viewsets
from django.views.generic import ListView, CreateView, UpdateView, DetailView
from django.urls import reverse_lazy
from django.shortcuts import redirect

from .forms import RolForm,RolFormEstado, UsuarioForm, UsuarioFormEstado, RestauranteForm, RestauranteFormEstado, MesaForm, MesaFormEstado, ReservaForm, ReservaFormEstado, ReservaMesaForm, ReservaMesaFormEstado, HistorialEstadoReservaForm, HistorialEstadoReservaFormEstado, SituacionExcepcionalForm, SituacionExcepcionalFormEstado

from .models import Rol
from .models import Usuario
from .models import Restaurante
from .models import Mesa
from .models import Reserva
from .models import ReservaMesa
from .models import HistorialEstadoReserva
from .models import SituacionExcepcional

from .serializer import RolSerializer
from .serializer import UsuarioSerializer
from .serializer import RestauranteSerializer
from .serializer import MesaSerializer
from .serializer import ReservaSerializer
from .serializer import ReservaMesaSerializer
from .serializer import HistorialEstadoReservaSerializer
from .serializer import SituacionExcepcionalSerializer

def home_page_view(request):
    # Django automatically looks inside your app's 'templates' folder
    return render(request, 'home.html')

#Roles

class RolListView(ListView):
    model = Rol
    template_name = "Rol/lista_rol.html"

class RolCreateView(CreateView):
     model = Rol
     form_class = RolForm
     template_name = 'Rol/crear_rol.html'
     success_url = reverse_lazy('lista_rol')

class RolUpdateView(UpdateView):
    model = Rol
    form_class = RolForm
    template_name = 'Rol/editar_rol.html'
    success_url = reverse_lazy('lista_rol')

class RolCambiarEstadoView(UpdateView):
    model = Rol
    form_class = RolFormEstado
    template_name = 'Rol/estado_rol.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_rol')

class RolDetailView(DetailView):
    model = Rol
    template_name = 'Rol/detalle_rol.html'

#Usuarios

class UsuarioListView(ListView):
    model = Usuario
    template_name = "Usuario/lista_usuario.html"

class UsuarioCreateView(CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'Usuario/crear_usuario.html'
    success_url = reverse_lazy('lista_usuario')

class UsuarioUpdateView(UpdateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'Usuario/editar_usuario.html'
    success_url = reverse_lazy('lista_usuario')

class UsuarioCambiarEstadoView(UpdateView):
    model = Usuario
    form_class = UsuarioFormEstado
    template_name = 'Usuario/estado_usuario.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_usuario')

class UsuarioDetailView(DetailView):
    model = Usuario
    template_name = 'Usuario/detalle_usuario.html'

#Restaurantes
class RestauranteListView(ListView):
    model = Restaurante
    template_name = "Restaurante/lista_restaurante.html"

class RestauranteCreateView(CreateView):
    model = Restaurante
    form_class = RestauranteForm
    template_name = 'Restaurante/crear_restaurante.html'
    success_url = reverse_lazy('lista_restaurante')

class RestauranteUpdateView(UpdateView):
    model = Restaurante
    form_class = RestauranteForm
    template_name = 'Restaurante/editar_restaurante.html'
    success_url = reverse_lazy('lista_restaurante')

class RestauranteCambiarEstadoView(UpdateView):
    model = Restaurante
    form_class = RestauranteFormEstado
    template_name = 'Restaurante/estado_restaurante.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_restaurante')

class RestauranteDetailView(DetailView):
    model = Restaurante
    template_name = 'Restaurante/detalle_restaurante.html'

#Mesas

class MesaListView(ListView):
    model = Mesa
    template_name = "Mesa/lista_mesa.html"


class MesaCreateView(CreateView):
    model = Mesa
    form_class = MesaForm
    template_name = 'Mesa/crear_mesa.html'
    success_url = reverse_lazy('lista_mesa')


class MesaUpdateView(UpdateView):
    model = Mesa
    form_class = MesaForm
    template_name = 'Mesa/editar_mesa.html'
    success_url = reverse_lazy('lista_mesa')


class MesaCambiarEstadoView(UpdateView):
    model = Mesa
    form_class = MesaFormEstado
    template_name = 'Mesa/estado_mesa.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_mesa')


class MesaDetailView(DetailView):
    model = Mesa
    template_name = 'Mesa/detalle_mesa.html'

#Reservas
class ReservaListView(ListView):
    model = Reserva
    template_name = "Reserva/lista_reserva.html"


class ReservaCreateView(CreateView):
    model = Reserva
    form_class = ReservaForm
    template_name = 'Reserva/crear_reserva.html'
    success_url = reverse_lazy('lista_reserva')


class ReservaUpdateView(UpdateView):
    model = Reserva
    form_class = ReservaForm
    template_name = 'Reserva/editar_reserva.html'
    success_url = reverse_lazy('lista_reserva')


class ReservaCambiarEstadoView(UpdateView):
    model = Reserva
    form_class = ReservaFormEstado
    template_name = 'Reserva/estado_reserva.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_reserva')


class ReservaDetailView(DetailView):
    model = Reserva
    template_name = 'Reserva/detalle_reserva.html'

#ReservaMesa
class ReservaMesaListView(ListView):
    model = ReservaMesa
    template_name = "ReservaMesa/lista_reservamesa.html"


class ReservaMesaCreateView(CreateView):
    model = ReservaMesa
    form_class = ReservaMesaForm
    template_name = 'ReservaMesa/crear_reservamesa.html'
    success_url = reverse_lazy('lista_reservamesa')


class ReservaMesaUpdateView(UpdateView):
    model = ReservaMesa
    form_class = ReservaMesaForm
    template_name = 'ReservaMesa/editar_reservamesa.html'
    success_url = reverse_lazy('lista_reservamesa')


class ReservaMesaCambiarEstadoView(UpdateView):
    model = ReservaMesa
    form_class = ReservaMesaFormEstado
    template_name = 'ReservaMesa/estado_reservamesa.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_reservamesa')


class ReservaMesaDetailView(DetailView):
    model = ReservaMesa
    template_name = 'ReservaMesa/detalle_reservamesa.html'

#HistorialEstadoReserva
class HistorialEstadoReservaListView(ListView):
    model = HistorialEstadoReserva
    template_name = "HistorialEstadoReserva/lista_historialestadoreserva.html"


class HistorialEstadoReservaCreateView(CreateView):
    model = HistorialEstadoReserva
    form_class = HistorialEstadoReservaForm
    template_name = 'HistorialEstadoReserva/crear_historialestadoreserva.html'
    success_url = reverse_lazy('lista_historialestadoreserva')


class HistorialEstadoReservaUpdateView(UpdateView):
    model = HistorialEstadoReserva
    form_class = HistorialEstadoReservaForm
    template_name = 'HistorialEstadoReserva/editar_historialestadoreserva.html'
    success_url = reverse_lazy('lista_historialestadoreserva')


class HistorialEstadoReservaCambiarEstadoView(UpdateView):
    model = HistorialEstadoReserva
    form_class = HistorialEstadoReservaFormEstado
    template_name = 'HistorialEstadoReserva/estado_historialestadoreserva.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_historialestadoreserva')


class HistorialEstadoReservaDetailView(DetailView):
    model = HistorialEstadoReserva
    template_name = 'HistorialEstadoReserva/detalle_historialestadoreserva.html'

#SituacionExcepcional
class SituacionExcepcionalListView(ListView):
    model = SituacionExcepcional
    template_name = "SituacionExcepcional/lista_situacionexcepcional.html"


class SituacionExcepcionalCreateView(CreateView):
    model = SituacionExcepcional
    form_class = SituacionExcepcionalForm
    template_name = 'SituacionExcepcional/crear_situacionexcepcional.html'
    success_url = reverse_lazy('lista_situacionexcepcional')


class SituacionExcepcionalUpdateView(UpdateView):
    model = SituacionExcepcional
    form_class = SituacionExcepcionalForm
    template_name = 'SituacionExcepcional/editar_situacionexcepcional.html'
    success_url = reverse_lazy('lista_situacionexcepcional')


class SituacionExcepcionalCambiarEstadoView(UpdateView):
    model = SituacionExcepcional
    form_class = SituacionExcepcionalFormEstado
    template_name = 'SituacionExcepcional/estado_situacionexcepcional.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_situacionexcepcional')


class SituacionExcepcionalDetailView(DetailView):
    model = SituacionExcepcional
    template_name = 'SituacionExcepcional/detalle_situacionexcepcional.html'