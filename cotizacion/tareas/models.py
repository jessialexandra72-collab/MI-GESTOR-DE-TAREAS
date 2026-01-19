from django.db import models

class Tarea(models.Model):
   
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_progreso', 'En Progreso'),
        ('completada', 'Completada'),
    ]

    titulo = models.CharField(max_length=200) 
    descripcion = models.TextField(blank=True, null=True) 
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente') 
    fecha_creacion = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return self.titulo