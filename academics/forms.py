from django import forms
from .models import Carrera, Materia, Alumno, Inscripcion
from django.core.exceptions import ValidationError

class CarreraForm(forms.ModelForm):
    class Meta:
        model = Carrera
        fields = ['nombre']

class MateriaForm(forms.ModelForm):
    class Meta:
        model = Materia
        fields = ['codigo','nombre','carrera','cupo']

    def clean_cupo(self):
        c = self.cleaned_data.get('cupo')
        if c is None or c <= 0:
            raise ValidationError("El cupo debe ser mayor a 0")
        return c

class AlumnoForm(forms.ModelForm):
    class Meta:
        model = Alumno
        fields = ['legajo','carrera']

class InscripcionForm(forms.ModelForm):
    class Meta:
        model = Inscripcion
        fields = ['alumno','materia']

    def clean(self):
        cleaned = super().clean()
        alumno = cleaned.get('alumno')
        materia = cleaned.get('materia')
        if alumno and materia:
            if materia.plazas_disponibles() <= 0:
                raise ValidationError("La materia no tiene cupo disponible.")
            if Inscripcion.objects.filter(alumno=alumno, materia=materia).exists():
                raise ValidationError("El alumno ya está inscripto en esa materia.")
        return cleaned
