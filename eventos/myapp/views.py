from django.shortcuts import render, redirect
from .forms import EventoForm, ParticipanteFormSet

def registrar_evento(request):
    error_participantes = None

    if request.method == 'POST':
        evento_form = EventoForm(request.POST)
        participante_formset = ParticipanteFormSet(request.POST, prefix='participantes')

        if evento_form.is_valid():
            # Guardar el evento primero
            evento = evento_form.save()

            # Validar que al menos un participante tenga datos
            participantes_validos = False
            for form in participante_formset:
                if form.is_valid() and form.has_changed() and form.cleaned_data.get('nombre') and form.cleaned_data.get('correo'):
                    participantes_validos = True
                    break

            if participantes_validos:
                # Guardar los participantes
                for form in participante_formset:
                    if form.is_valid() and form.has_changed() and form.cleaned_data.get('nombre') and form.cleaned_data.get('correo'):
                        participante = form.save(commit=False)
                        participante.evento = evento  # Asignar el evento al participante
                        participante.save()
                return render(request, 'eventos/confirmacion.html', {'evento': evento})
            else:
                # Eliminar el evento si no hay participantes válidos
                evento.delete()
                error_participantes = "Debe registrar al menos un participante con nombre y correo válidos."
    else:
        evento_form = EventoForm()
        participante_formset = ParticipanteFormSet(prefix='participantes')

    return render(request, 'eventos/registrar_evento.html', {
        'evento_form': evento_form,
        'participante_formset': participante_formset,
        'error_participantes': error_participantes,
    })



def index(request):
    return render(request, 'index.html')