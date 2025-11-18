from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarea
from .forms import TareaForm

def lista_tareas(request):
    tareas = Tarea.objects.all()
    
    # Lógica simulada: Contar cuántas tareas están completadas manualmente
    contador = 0
    tareas_list = list(tareas)
    i = 0
    completadas = 0
    while i < len(tareas_list):
        if tareas_list[i].estado == True:
            completadas += 1
        i += 1
    
    return render(request, 'core/lista_tareas.html', {
        'tareas': tareas, 
        'completadas': completadas
    })

# CREATE (Crear datos)
def crear_tarea(request):
    if request.method == 'POST': # Estructura de control IF
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm()
    return render(request, 'core/form_tarea.html', {'form': form, 'accion': 'Crear'})

# UPDATE (Actualizar datos) 
def editar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'core/form_tarea.html', {'form': form, 'accion': 'Editar'})

# DELETE (Eliminar datos) 
def eliminar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    if request.method == 'POST':
        tarea.delete()
        return redirect('lista_tareas')
    return render(request, 'core/eliminar_tarea.html', {'tarea': tarea})

def cambiar_estado(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    # Esta linea invierte el valor: Si es True pasa a False, y viceversa
    tarea.estado = not tarea.estado 
    tarea.save()
    return redirect('lista_tareas')