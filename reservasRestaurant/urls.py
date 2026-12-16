from django.urls import path,include
from rest_framework import routers, permissions
from reservasRestaurant import views
from django.contrib.auth import views as auth_views
from django.contrib import admin
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

router = routers.DefaultRouter()

router.register(r'rol', views.RolViewSet)
router.register(r'usuario', views.UsuarioViewSet)
router.register(r'restaurante', views.RestauranteViewSet)
router.register(r'mesa', views.MesaViewSet)
router.register(r'reserva', views.ReservaViewSet)
router.register(r'reservamesa', views.ReservaMesaViewSet)
router.register(r'historialestadoreserva', views.HistorialEstadoReservaViewSet)
router.register(r'situacionexcepcional', views.SituacionExcepcionalViewSet)

schema_view = get_schema_view(
    openapi.Info(
        title="API Mesa & Sala — Reservas de Restaurante",
        default_version='v1',
        description="Documentación automática de la API REST de reservasRestaurant",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('api/', include(router.urls)),

    path('Rol/', views.RolListView.as_view(), name='lista_rol'),
    path('Rol/crear', views.RolCreateView.as_view(), name='crear_rol'),
    path('Rol/<int:pk>/editar', views.RolUpdateView.as_view(), name='editar_rol'),
    path('Rol/<int:pk>/estado', views.RolCambiarEstadoView.as_view(), name='estado_rol'),
    path('Rol/<int:pk>/detalle', views.RolDetailView.as_view(), name='detalle_rol'),

    path('Usuario/', views.UsuarioListView.as_view(), name='lista_usuario'),
    path('Usuario/crear/', views.UsuarioCreateView.as_view(), name='crear_usuario'),
    path('Usuario/<int:pk>/editar/', views.UsuarioUpdateView.as_view(), name='editar_usuario'),
    path('Usuario/<int:pk>/estado/', views.UsuarioCambiarEstadoView.as_view(), name='estado_usuario'),
    path('Usuario/<int:pk>/', views.UsuarioDetailView.as_view(), name='detalle_usuario'),

    path('Restaurante/', views.RestauranteListView.as_view(), name='lista_restaurante'),
    path('Restaurante/crear/', views.RestauranteCreateView.as_view(), name='crear_restaurante'),
    path('Restaurante/<int:pk>/editar/', views.RestauranteUpdateView.as_view(), name='editar_restaurante'),
    path('Restaurante/<int:pk>/estado/', views.RestauranteCambiarEstadoView.as_view(), name='estado_restaurante'),
    path('Restaurante/<int:pk>/', views.RestauranteDetailView.as_view(), name='detalle_restaurante'),

    path('Mesa/', views.MesaListView.as_view(), name='lista_mesa'),
    path('Mesa/crear/', views.MesaCreateView.as_view(), name='crear_mesa'),
    path('Mesa/<int:pk>/editar/', views.MesaUpdateView.as_view(), name='editar_mesa'),
    path('Mesa/<int:pk>/estado/', views.MesaCambiarEstadoView.as_view(), name='estado_mesa'),
    path('Mesa/<int:pk>/', views.MesaDetailView.as_view(), name='detalle_mesa'),

    path('Reserva/', views.ReservaListView.as_view(), name='lista_reserva'),
    path('Reserva/crear/', views.ReservaCreateView.as_view(), name='crear_reserva'),
    path('Reserva/<int:pk>/editar/', views.ReservaUpdateView.as_view(), name='editar_reserva'),
    path('Reserva/<int:pk>/estado/', views.ReservaCambiarEstadoView.as_view(), name='estado_reserva'),
    path('Reserva/<int:pk>/', views.ReservaDetailView.as_view(), name='detalle_reserva'),

    path('ReservaMesa/', views.ReservaMesaListView.as_view(), name='lista_reservamesa'),
    path('ReservaMesa/crear/', views.ReservaMesaCreateView.as_view(), name='crear_reservamesa'),
    path('ReservaMesa/<int:pk>/editar/', views.ReservaMesaUpdateView.as_view(), name='editar_reservamesa'),
    path('ReservaMesa/<int:pk>/estado/', views.ReservaMesaCambiarEstadoView.as_view(), name='estado_reservamesa'),
    path('ReservaMesa/<int:pk>/', views.ReservaMesaDetailView.as_view(), name='detalle_reservamesa'),

    path('HistorialEstadoReserva/', views.HistorialEstadoReservaListView.as_view(), name='lista_historialestadoreserva'),
    path('HistorialEstadoReserva/crear/', views.HistorialEstadoReservaCreateView.as_view(), name='crear_historialestadoreserva'),
    path('HistorialEstadoReserva/<int:pk>/editar/', views.HistorialEstadoReservaUpdateView.as_view(), name='editar_historialestadoreserva'),
    path('HistorialEstadoReserva/<int:pk>/estado/', views.HistorialEstadoReservaCambiarEstadoView.as_view(), name='estado_historialestadoreserva'),
    path('HistorialEstadoReserva/<int:pk>/', views.HistorialEstadoReservaDetailView.as_view(), name='detalle_historialestadoreserva'),

    path('SituacionExcepcional/', views.SituacionExcepcionalListView.as_view(), name='lista_situacionexcepcional'),
    path('SituacionExcepcional/crear/', views.SituacionExcepcionalCreateView.as_view(), name='crear_situacionexcepcional'),
    path('SituacionExcepcional/<int:pk>/editar/', views.SituacionExcepcionalUpdateView.as_view(), name='editar_situacionexcepcional'),
    path('SituacionExcepcional/<int:pk>/estado/', views.SituacionExcepcionalCambiarEstadoView.as_view(), name='estado_situacionexcepcional'),
    path('SituacionExcepcional/<int:pk>/', views.SituacionExcepcionalDetailView.as_view(), name='detalle_situacionexcepcional'),

    path('grupos/', views.ListadoGrupos.as_view(), name='lista_grupos'),
    path('grupos/crear/', views.CrearGrupo.as_view(), name='crear_grupo'),
    path('grupos/editar/<int:pk>/', views.ActualizarGrupo.as_view(), name='editar_grupo'),
    path('grupos/eliminar/<int:pk>/', views.EliminarGrupo.as_view(), name='eliminar_grupo'),

    path('accounts/', include('django.contrib.auth.urls')),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('registro/', views.registro, name='registro'),

    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]