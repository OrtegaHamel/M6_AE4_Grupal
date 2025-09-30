from django.db import models
import datetime
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

class Evento(models.Model):
    nombre = models.CharField(max_length=100)  # Obligatorio, no puede ser null ni vacío
    fecha = models.DateField(default=datetime.date.today)
    ubicacion = models.CharField(max_length=100, blank=True, null=True)  # Opcional

    def __str__(self):
        return self.nombre

class Participante(models.Model):
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='participantes')
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()

    def clean(self):
        # Solo validar unicidad si el participante ya tiene un evento asignado
        if hasattr(self, 'evento') and self.evento and self.correo:
            if Participante.objects.filter(evento=self.evento, correo=self.correo).exclude(pk=self.pk).exists():
                raise ValidationError({'correo': 'Este correo ya está registrado para este evento.'})

    def __str__(self):
        return f"{self.nombre} ({self.correo})"
