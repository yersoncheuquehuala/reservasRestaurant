from django import forms
from reservasRestaurant.models import Rol, Usuario, Restaurante, Mesa, Reserva, ReservaMesa, HistorialEstadoReserva, SituacionExcepcional
from django.contrib.auth.models import Group, Permission

class RolForm(forms.ModelForm):
    class Meta:
        model = Rol
        fields = ['nombre','descripcion','nivel_acceso','es_administrador']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Administrador, Recepcionista, Cliente'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descripción de los permisos y alcance del rol...'
            }),
            'nivel_acceso': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 10,
                'placeholder': 'Ej: 1'
            }),
            'es_administrador': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

class RolFormEstado(forms.ModelForm):
    class Meta:
        model = Rol
        fields = ['activo']
        widgets = {
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class UsuarioForm(forms.ModelForm):
    confirmar_password = forms.CharField(
        label='Confirmar contraseña',
        required=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Repite la contraseña'})
    )

    class Meta:
        model = Usuario
        fields = [
            'username',
            'rol',
            'nombre',
            'apellidos',
            'email',
            'telefono',
            'password',
            'confirmar_password',
        ]
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de usuario'}),
            'rol': forms.Select(attrs={'class': 'form-select'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombres del usuario'}),
            'apellidos': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellidos del usuario'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'usuario@correo.cl'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+56912345678'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Contraseña'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            # Al editar, permite dejar la contraseña en blanco para no cambiarla
            self.fields['password'].required = False
            self.fields['confirmar_password'].required = False
        else:
            # Al crear, obliga a ingresar contraseña
            self.fields['password'].required = True
            self.fields['confirmar_password'].required = True

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirmar = cleaned_data.get('confirmar_password')

        if password or confirmar:
            if password != confirmar:
                self.add_error('confirmar_password', 'Las contraseñas no coinciden.')
        return cleaned_data

    def save(self, commit=True):
        password_anterior = self.instance.password if self.instance.pk else None
        user = super().save(commit=False)
        password = self.cleaned_data.get('password')

        if password:
            user.set_password(password)
        elif password_anterior:
            user.password = password_anterior

        if commit:
            user.save()
        return user


class UsuarioFormEstado(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['activo']
        widgets = {
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class RestauranteForm(forms.ModelForm):
    class Meta:
        model = Restaurante
        fields = [
            'nombre',
            'direccion',
            'telefono',
            'email_contacto',
            'sitio_web',
            'hora_apertura',
            'hora_cierre',
            'capacidad_total',
            'tiempo_tolerancia_minutos',
            'informacion_publica',
            'politicas_internas_privadas',
        ]
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del restaurante'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dirección o calle'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+56912345678'}),
            'email_contacto': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'contacto@restaurante.cl'}),
            'sitio_web': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
            'hora_apertura': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'hora_cierre': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'capacidad_total': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'tiempo_tolerancia_minutos': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'informacion_publica': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'politicas_internas_privadas': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class RestauranteFormEstado(forms.ModelForm):
    class Meta:
        model = Restaurante
        fields = ['activo']
        widgets = {
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class MesaForm(forms.ModelForm):
    class Meta:
        model = Mesa
        fields = [
            'restaurante',
            'codigo_mesa',
            'numero_mesa',
            'capacidad_personas',
            'ubicacion',
            'disponible',
        ]
        widgets = {
            'restaurante': forms.Select(attrs={
                'class': 'form-select'
            }),
            'codigo_mesa': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej. M-01 o SAL-A1'
            }),
            'numero_mesa': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
            'capacidad_personas': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
            'ubicacion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej. Terraza, Salón principal, Barra'
            }),
            'disponible': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }


class MesaFormEstado(forms.ModelForm):
    class Meta:
        model = Mesa
        fields = ['activo']
        widgets = {
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

ESTADOS_RESERVA = [
    ('Pendiente', 'Pendiente'),
    ('Confirmada', 'Confirmada'),
    ('En curso', 'En curso'),
    ('Completada', 'Completada'),
    ('Cancelada', 'Cancelada'),
    ('No show', 'No show'),
]


ESTADOS_RESERVA = [
    ('', 'Seleccione un estado'),
    ('Pendiente', 'Pendiente'),
    ('Confirmada', 'Confirmada'),
    ('En curso', 'En curso'),
    ('Completada', 'Completada'),
    ('Cancelada', 'Cancelada'),
    ('No asistió', 'No asistió'),
]


class ReservaForm(forms.ModelForm):
    estado = forms.ChoiceField(
        choices=ESTADOS_RESERVA,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    class Meta:
        model = Reserva
        fields = [
            'cliente',
            'restaurante',
            'codigo_reserva',
            'fecha_reserva',
            'hora_inicio',
            'hora_fin',
            'cantidad_personas',
            'estado',
            'observaciones_publicas_cliente',
            'notas_privadas_administrador',
        ]
        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'restaurante': forms.Select(attrs={'class': 'form-select'}),
            'codigo_reserva': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. RES-2026-001'}),
            'fecha_reserva': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'hora_inicio': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'hora_fin': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'cantidad_personas': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'observaciones_publicas_cliente': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Observaciones visibles para el cliente...'}),
            'notas_privadas_administrador': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Notas internas del local...'}),
        }


class ReservaFormEstado(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['activo']
        widgets = {
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

class ReservaMesaForm(forms.ModelForm):
    class Meta:
        model = ReservaMesa
        fields = [
            'reserva',
            'mesa',
        ]
        widgets = {
            'reserva': forms.Select(attrs={
                'class': 'form-select'
            }),
            'mesa': forms.Select(attrs={
                'class': 'form-select'
            }),
        }


class ReservaMesaFormEstado(forms.ModelForm):
    class Meta:
        model = ReservaMesa
        fields = ['activo']
        widgets = {
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

ESTADOS_RESERVA = [
    ('', 'Seleccione un estado'),
    ('Pendiente', 'Pendiente'),
    ('Confirmada', 'Confirmada'),
    ('En curso', 'En curso'),
    ('Completada', 'Completada'),
    ('Cancelada', 'Cancelada'),
    ('No show', 'No show'),
]


class HistorialEstadoReservaForm(forms.ModelForm):
    estado_anterior = forms.ChoiceField(
        choices=ESTADOS_RESERVA,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    estado_nuevo = forms.ChoiceField(
        choices=ESTADOS_RESERVA,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    class Meta:
        model = HistorialEstadoReserva
        fields = [
            'reserva',
            'usuario_responsable',
            'estado_anterior',
            'estado_nuevo',
            'motivo_cambio',
            'es_visible_cliente',
        ]
        widgets = {
            'reserva': forms.Select(attrs={
                'class': 'form-select'
            }),
            'usuario_responsable': forms.Select(attrs={
                'class': 'form-select'
            }),
            'motivo_cambio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Describe el motivo del cambio de estado...'
            }),
            'es_visible_cliente': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }


class HistorialEstadoReservaFormEstado(forms.ModelForm):
    class Meta:
        model = HistorialEstadoReserva
        fields = ['activo']
        widgets = {
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

TIPOS_SITUACION = [
    ('', 'Seleccione un tipo de situación'),
    ('Corte de suministros', 'Corte de suministros (luz, agua, gas)'),
    ('Falla de equipamiento', 'Falla de equipamiento / cocina'),
    ('Sobrecupo', 'Sobrecupo / Overbooking'),
    ('Incidente con cliente', 'Incidente con cliente'),
    ('Cierre de emergencia', 'Cierre de emergencia'),
    ('Mantenimiento urgente', 'Mantenimiento urgente'),
    ('Otro', 'Otro'),
]


class SituacionExcepcionalForm(forms.ModelForm):
    tipo_situacion = forms.ChoiceField(
        choices=TIPOS_SITUACION,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )

    class Meta:
        model = SituacionExcepcional
        fields = [
            'restaurante',
            'reserva',
            'usuario_registro',
            'tipo_situacion',
            'fecha_suceso',
            'hora_suceso',
            'descripcion_publica',
            'detalle_privado_auditoria',
            'afecta_disponibilidad',
            'resuelto',
        ]
        widgets = {
            'restaurante': forms.Select(attrs={
                'class': 'form-select'
            }),
            'reserva': forms.Select(attrs={
                'class': 'form-select'
            }),
            'usuario_registro': forms.Select(attrs={
                'class': 'form-select'
            }),
            'fecha_suceso': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'hora_suceso': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),
            'descripcion_publica': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Mensaje opcional visible para clientes...'
            }),
            'detalle_privado_auditoria': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Detalle interno obligatorio para auditoría...'
            }),
            'afecta_disponibilidad': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'resuelto': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['reserva'].required = False
        self.fields['reserva'].empty_label = 'Sin reserva asociada (incidencia general)'
        self.fields['descripcion_publica'].required = False

        opciones = list(TIPOS_SITUACION)
        valor_actual = self.instance.tipo_situacion if self.instance and self.instance.pk else None
        if valor_actual and not any(val == valor_actual for val, _ in opciones):
            opciones.insert(1, (valor_actual, f"{valor_actual} (actual)"))
        self.fields['tipo_situacion'].choices = opciones


class SituacionExcepcionalFormEstado(forms.ModelForm):
    class Meta:
        model = SituacionExcepcional
        fields = ['activo']
        widgets = {
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

class FormularioGrupo(forms.ModelForm):
  permissions = forms.ModelMultipleChoiceField(
      queryset=Permission.objects.all(),
      required=False,
      widget=forms.CheckboxSelectMultiple
  )
  usuarios = forms.ModelMultipleChoiceField(
      queryset=Usuario.objects.all(),
      required=False,
      widget=forms.CheckboxSelectMultiple
  )

  class Meta:
      model = Group
      fields = ["name", "permissions"]

  def __init__(self, *args, **kwargs):
      super().__init__(*args, **kwargs)
      if self.instance.pk:
          self.fields["usuarios"].initial = self.instance.user_set.all()

  def save(self, commit=True):
      grupo = super().save(commit=commit)
      if commit:
          grupo.user_set.set(self.cleaned_data["usuarios"])
      return grupo