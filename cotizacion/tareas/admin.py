from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Tarea 

class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'estado', 'fecha_creacion')
    readonly_fields = ('fecha_creacion',)

admin.site.register(Tarea) 