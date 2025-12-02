# academics/admin.py
from django.contrib import admin
from .models import Carrera, Materia, Alumno, Inscripcion

@admin.register(Carrera)
class CarreraAdmin(admin.ModelAdmin):
    list_display = ('nombre',)
    search_fields = ('nombre',)

@admin.register(Materia)
class MateriaAdmin(admin.ModelAdmin):
    list_display = ('codigo','nombre','carrera','cupo','plazas_disponibles')
    list_filter = ('carrera',)
    search_fields = ('nombre','codigo')

@admin.register(Alumno)
class AlumnoAdmin(admin.ModelAdmin):
    list_display = ('legajo','get_nombre','carrera')
    search_fields = ('legajo','user__first_name','user__last_name','user__dni','user__email')

    def get_nombre(self, obj):
        return obj.user.get_full_name()
    get_nombre.short_description = 'Nombre'

@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ('alumno','materia','fecha')
    list_filter = ('materia__carrera',)
    search_fields = ('alumno__legajo','alumno__user__dni','materia__nombre')
