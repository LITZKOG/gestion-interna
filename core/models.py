from django.db import models

# Tabla 1
class Departamento(models.Model):
    nombre = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nombre

# Tabla 2
class Empleado(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre

# Tabla 3
class Proyecto(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()

    def __str__(self):
        return self.titulo

# Tabla 4 
class Tarea(models.Model):
    titulo = models.CharField(max_length=200)
    estado = models.BooleanField(default=False) # False=Pendiente, True=Completada
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE)
    asignado_a = models.ForeignKey(Empleado, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.titulo