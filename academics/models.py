# academics/models.py
from django.db import models
from django.conf import settings

class Carrera(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Materia(models.Model):
    nombre = models.CharField(max_length=100)
    codigo = models.CharField(max_length=20, unique=True)
    carrera = models.ForeignKey(Carrera, on_delete=models.CASCADE, related_name='materias')
    cupo = models.PositiveIntegerField(default=30)

    class Meta:
        unique_together = ('nombre','carrera')
        ordering = ['codigo']

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

    def plazas_disponibles(self):
        inscriptos = self.inscripciones.count()
        return max(self.cupo - inscriptos, 0)


class Alumno(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='alumno_profile')
    legajo = models.CharField(max_length=30, unique=True)
    carrera = models.ForeignKey(Carrera, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ['legajo']

    def __str__(self):
        return f"{self.legajo} - {self.user.get_full_name() or self.user.email}"


class Inscripcion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, related_name='inscripciones')
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE, related_name='inscripciones')
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('alumno', 'materia')
        ordering = ['-fecha']

    def __str__(self):
        return f"{self.alumno} => {self.materia}"
