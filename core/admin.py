from django.contrib import admin
from .models import Departamento, Empleado, Proyecto, Tarea

admin.site.register(Departamento)
admin.site.register(Empleado)
admin.site.register(Proyecto)
admin.site.register(Tarea)