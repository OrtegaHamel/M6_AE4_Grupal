from django import forms
from django.forms import formset_factory
from django.core.exceptions import ValidationError
from .models import Evento, Participante
from datetime import date

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ['nombre', 'fecha', 'ubicacion']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
        }
        error_messages = {
            'nombre': {
                'required': 'Por favor, ingresa un nombre para el evento.',
            },
        }

    def clean_fecha(self):
        fecha = self.cleaned_data['fecha']
        if fecha < date.today():
            raise ValidationError("La fecha del evento debe ser futura.")
        return fecha

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre']
        if len(nombre) > 100:
            raise ValidationError("El nombre del evento no debe superar los 100 caracteres.")
        return nombre

class ParticipanteForm(forms.ModelForm):
    class Meta:
        model = Participante
        fields = ['nombre', 'correo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
        }

# Creamos un FormSet para manejar múltiples participantes
ParticipanteFormSet = formset_factory(ParticipanteForm, extra=3)
