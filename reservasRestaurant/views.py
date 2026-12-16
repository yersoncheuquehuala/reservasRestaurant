from django.shortcuts import render
from rest_framework import viewsets
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import (LoginRequiredMixin, PermissionRequiredMixin)
from django.contrib.auth.models import Group

from .forms import RolForm,RolFormEstado, UsuarioForm, UsuarioFormEstado, RestauranteForm, RestauranteFormEstado, MesaForm, MesaFormEstado, ReservaForm, ReservaFormEstado, ReservaMesaForm, ReservaMesaFormEstado, HistorialEstadoReservaForm, HistorialEstadoReservaFormEstado, SituacionExcepcionalForm, SituacionExcepcionalFormEstado, FormularioGrupo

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
    # Almacenar data en SESSION
    request.session['mensaje_bienvenida'] = '¡Bienvenido!'

    # Obtener data desde SESSION
    mensaje_bienvenida = request.session.get('mensaje_bienvenida')

    # Remover data desde SESSION
    if 'mensaje_bienvenida' in request.session:
        del request.session['mensaje_bienvenida']

    # Django automatically looks inside your app's 'templates' folder
    return render(request, 'home.html')

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registro Exitoso. ¡Bienvenido!")
            return redirect('/')
        else:
            messages.error(request, "No ha sido posible Registrarlo. Por favor revise el formulario por errores.")
    else:
        form = UserCreationForm()
    return render(request, 'registro.html', {'form':form})

# Grupos
class GrupoBaseMixin(LoginRequiredMixin, PermissionRequiredMixin):
    model = Group
    success_url = reverse_lazy('lista_grupos')


class ListadoGrupos(GrupoBaseMixin, ListView):
    permission_required = "auth.view_group"
    template_name = "grupo/lista_grupos.html"


class CrearGrupo(GrupoBaseMixin, CreateView):
    permission_required = "auth.add_group"
    form_class = FormularioGrupo
    template_name = "grupo/formulario_grupo.html"


class ActualizarGrupo(GrupoBaseMixin, UpdateView):
    permission_required = "auth.change_group"
    form_class = FormularioGrupo
    template_name = "grupo/editar_grupo.html"


class EliminarGrupo(GrupoBaseMixin, DeleteView):
    permission_required = "auth.delete_group"
    template_name = "grupo/eliminar_grupo.html"

#Roles


class RolListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = "reservasRestaurant.view_rol"
    authentication_classes = [SessionAuthentication]
    model = Rol
    template_name = "Rol/lista_rol.html"

class RolCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
     permission_required = "reservasRestaurant.add_rol"
     model = Rol
     form_class = RolForm
     template_name = 'Rol/crear_rol.html'
     success_url = reverse_lazy('lista_rol')

class RolUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_rol"
    model = Rol
    form_class = RolForm
    template_name = 'Rol/editar_rol.html'
    success_url = reverse_lazy('lista_rol')

class RolCambiarEstadoView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_rol"
    model = Rol
    form_class = RolFormEstado
    template_name = 'Rol/estado_rol.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_rol')

class RolDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = "reservasRestaurant.view_rol"
    model = Rol
    template_name = 'Rol/detalle_rol.html'

#Usuarios

class UsuarioListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = "reservasRestaurant.view_usuario"
    model = Usuario
    template_name = "Usuario/lista_usuario.html"

class UsuarioCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "reservasRestaurant.add_usuario"
    model = Usuario
    form_class = UsuarioForm
    template_name = 'Usuario/crear_usuario.html'
    success_url = reverse_lazy('lista_usuario')

class UsuarioUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_usuario"
    model = Usuario
    form_class = UsuarioForm
    template_name = 'Usuario/editar_usuario.html'
    success_url = reverse_lazy('lista_usuario')

class UsuarioCambiarEstadoView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_usuario"
    model = Usuario
    form_class = UsuarioFormEstado
    template_name = 'Usuario/estado_usuario.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_usuario')

class UsuarioDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = "reservasRestaurant.view_usuario"
    model = Usuario
    template_name = 'Usuario/detalle_usuario.html'

#Restaurantes
class RestauranteListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = "reservasRestaurant.view_restaurante"
    model = Restaurante
    template_name = "Restaurante/lista_restaurante.html"

class RestauranteCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "reservasRestaurant.add_restaurante"
    model = Restaurante
    form_class = RestauranteForm
    template_name = 'Restaurante/crear_restaurante.html'
    success_url = reverse_lazy('lista_restaurante')

class RestauranteUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_restaurante"
    model = Restaurante
    form_class = RestauranteForm
    template_name = 'Restaurante/editar_restaurante.html'
    success_url = reverse_lazy('lista_restaurante')

class RestauranteCambiarEstadoView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_restaurante"
    model = Restaurante
    form_class = RestauranteFormEstado
    template_name = 'Restaurante/estado_restaurante.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_restaurante')

class RestauranteDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = "reservasRestaurant.view_restaurante"
    model = Restaurante
    template_name = 'Restaurante/detalle_restaurante.html'

#Mesas

class MesaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = "reservasRestaurant.view_mesa"
    model = Mesa
    template_name = "Mesa/lista_mesa.html"


class MesaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "reservasRestaurant.add_mesa"
    model = Mesa
    form_class = MesaForm
    template_name = 'Mesa/crear_mesa.html'
    success_url = reverse_lazy('lista_mesa')


class MesaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_mesa"
    model = Mesa
    form_class = MesaForm
    template_name = 'Mesa/editar_mesa.html'
    success_url = reverse_lazy('lista_mesa')


class MesaCambiarEstadoView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_mesa"
    model = Mesa
    form_class = MesaFormEstado
    template_name = 'Mesa/estado_mesa.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_mesa')


class MesaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = "reservasRestaurant.view_mesa"
    model = Mesa
    template_name = 'Mesa/detalle_mesa.html'

#Reservas
class ReservaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = "reservasRestaurant.view_reserva"
    model = Reserva
    template_name = "Reserva/lista_reserva.html"


class ReservaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "reservasRestaurant.add_reserva"
    model = Reserva
    form_class = ReservaForm
    template_name = 'Reserva/crear_reserva.html'
    success_url = reverse_lazy('lista_reserva')


class ReservaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_reserva"
    model = Reserva
    form_class = ReservaForm
    template_name = 'Reserva/editar_reserva.html'
    success_url = reverse_lazy('lista_reserva')


class ReservaCambiarEstadoView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_reserva"
    model = Reserva
    form_class = ReservaFormEstado
    template_name = 'Reserva/estado_reserva.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_reserva')


class ReservaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = "reservasRestaurant.view_reserva"
    model = Reserva
    template_name = 'Reserva/detalle_reserva.html'

#ReservaMesa
class ReservaMesaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = "reservasRestaurant.view_reservamesa"
    model = ReservaMesa
    template_name = "ReservaMesa/lista_reservamesa.html"


class ReservaMesaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "reservasRestaurant.add_reservamesa"
    model = ReservaMesa
    form_class = ReservaMesaForm
    template_name = 'ReservaMesa/crear_reservamesa.html'
    success_url = reverse_lazy('lista_reservamesa')


class ReservaMesaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_reservamesa"
    model = ReservaMesa
    form_class = ReservaMesaForm
    template_name = 'ReservaMesa/editar_reservamesa.html'
    success_url = reverse_lazy('lista_reservamesa')


class ReservaMesaCambiarEstadoView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_reservamesa"
    model = ReservaMesa
    form_class = ReservaMesaFormEstado
    template_name = 'ReservaMesa/estado_reservamesa.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_reservamesa')


class ReservaMesaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = "reservasRestaurant.view_reservamesa"
    model = ReservaMesa
    template_name = 'ReservaMesa/detalle_reservamesa.html'

#HistorialEstadoReserva
class HistorialEstadoReservaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = "reservasRestaurant.view_historialestadoreserva"
    model = HistorialEstadoReserva
    template_name = "HistorialEstadoReserva/lista_historialestadoreserva.html"


class HistorialEstadoReservaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "reservasRestaurant.add_historialestadoreserva"
    model = HistorialEstadoReserva
    form_class = HistorialEstadoReservaForm
    template_name = 'HistorialEstadoReserva/crear_historialestadoreserva.html'
    success_url = reverse_lazy('lista_historialestadoreserva')


class HistorialEstadoReservaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_historialestadoreserva"
    model = HistorialEstadoReserva
    form_class = HistorialEstadoReservaForm
    template_name = 'HistorialEstadoReserva/editar_historialestadoreserva.html'
    success_url = reverse_lazy('lista_historialestadoreserva')


class HistorialEstadoReservaCambiarEstadoView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_historialestadoreserva"
    model = HistorialEstadoReserva
    form_class = HistorialEstadoReservaFormEstado
    template_name = 'HistorialEstadoReserva/estado_historialestadoreserva.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_historialestadoreserva')


class HistorialEstadoReservaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = "reservasRestaurant.view_historialestadoreserva"
    model = HistorialEstadoReserva
    template_name = 'HistorialEstadoReserva/detalle_historialestadoreserva.html'

#SituacionExcepcional
class SituacionExcepcionalListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    permission_required = "reservasRestaurant.view_situacionexcepcional"
    model = SituacionExcepcional
    template_name = "SituacionExcepcional/lista_situacionexcepcional.html"


class SituacionExcepcionalCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = "reservasRestaurant.add_situacionexcepcional"
    model = SituacionExcepcional
    form_class = SituacionExcepcionalForm
    template_name = 'SituacionExcepcional/crear_situacionexcepcional.html'
    success_url = reverse_lazy('lista_situacionexcepcional')


class SituacionExcepcionalUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_situacionexcepcional"
    model = SituacionExcepcional
    form_class = SituacionExcepcionalForm
    template_name = 'SituacionExcepcional/editar_situacionexcepcional.html'
    success_url = reverse_lazy('lista_situacionexcepcional')


class SituacionExcepcionalCambiarEstadoView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = "reservasRestaurant.change_situacionexcepcional"
    model = SituacionExcepcional
    form_class = SituacionExcepcionalFormEstado
    template_name = 'SituacionExcepcional/estado_situacionexcepcional.html'

    def form_valid(self, form):
        self.object = form.save()
        return redirect('lista_situacionexcepcional')


class SituacionExcepcionalDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    permission_required = "reservasRestaurant.view_situacionexcepcional"
    model = SituacionExcepcional
    template_name = 'SituacionExcepcional/detalle_situacionexcepcional.html'


# API REST (ViewSets)
class RolViewSet(viewsets.ModelViewSet):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer
    permission_classes = [IsAuthenticated]

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated]

class RestauranteViewSet(viewsets.ModelViewSet):
    queryset = Restaurante.objects.all()
    serializer_class = RestauranteSerializer
    permission_classes = [IsAuthenticated]

class MesaViewSet(viewsets.ModelViewSet):
    queryset = Mesa.objects.all()
    serializer_class = MesaSerializer
    permission_classes = [IsAuthenticated]

class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer
    permission_classes = [IsAuthenticated]

class ReservaMesaViewSet(viewsets.ModelViewSet):
    queryset = ReservaMesa.objects.all()
    serializer_class = ReservaMesaSerializer
    permission_classes = [IsAuthenticated]

class HistorialEstadoReservaViewSet(viewsets.ModelViewSet):
    queryset = HistorialEstadoReserva.objects.all()
    serializer_class = HistorialEstadoReservaSerializer
    permission_classes = [IsAuthenticated]

class SituacionExcepcionalViewSet(viewsets.ModelViewSet):
    queryset = SituacionExcepcional.objects.all()
    serializer_class = SituacionExcepcionalSerializer
    permission_classes = [IsAuthenticated]