from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Carrera, Materia, Alumno, Inscripcion
from .forms import CarreraForm, MateriaForm, AlumnoForm, InscripcionForm
from django.contrib import messages

class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_staff

    def handle_no_permission(self):
        messages.error(self.request, "No tenés permisos para acceder a esa página.")
        return redirect('home')

# Home público (puedes usar el template que ya tenés)
from django.views.generic import TemplateView
class HomeView(TemplateView):
    template_name = 'home.html'

# CARRERAS
class CarreraListView(LoginRequiredMixin, generic.ListView):
    model = Carrera
    template_name = 'academics/carrera_list.html'
    context_object_name = 'carreras'

class CarreraCreateView(StaffRequiredMixin, generic.CreateView):
    model = Carrera
    form_class = CarreraForm
    template_name = 'academics/carrera_form.html'
    success_url = reverse_lazy('academics:carrera_list')

class CarreraUpdateView(StaffRequiredMixin, generic.UpdateView):
    model = Carrera
    form_class = CarreraForm
    template_name = 'academics/carrera_form.html'
    success_url = reverse_lazy('academics:carrera_list')

class CarreraDeleteView(StaffRequiredMixin, generic.DeleteView):
    model = Carrera
    template_name = 'academics/confirm_delete.html'
    success_url = reverse_lazy('academics:carrera_list')

    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        # evitar eliminar si tiene materias o alumnos asociados
        if self.object.materias.exists() or getattr(self.object, 'alumno_set', None) and self.object.alumno_set.exists():
            messages.error(request, "No se puede eliminar la carrera: tiene materias o alumnos asociados.")
            return redirect(self.success_url)
        return super().delete(request, *args, **kwargs)

# MATERIAS
class MateriaListView(LoginRequiredMixin, generic.ListView):
    model = Materia
    template_name = 'academics/materia_list.html'
    context_object_name = 'materias'

class MateriaCreateView(StaffRequiredMixin, generic.CreateView):
    model = Materia
    form_class = MateriaForm
    template_name = 'academics/materia_form.html'
    success_url = reverse_lazy('academics:materia_list')

class MateriaUpdateView(StaffRequiredMixin, generic.UpdateView):
    model = Materia
    form_class = MateriaForm
    template_name = 'academics/materia_form.html'
    success_url = reverse_lazy('academics:materia_list')

class MateriaDeleteView(StaffRequiredMixin, generic.DeleteView):
    model = Materia
    template_name = 'academics/confirm_delete.html'
    success_url = reverse_lazy('academics:materia_list')

    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        if self.object.inscripciones.exists():
            messages.error(request, "No se puede eliminar la materia: tiene inscripciones activas.")
            return redirect(self.success_url)
        return super().delete(request, *args, **kwargs)

# ALUMNOS
class AlumnoListView(StaffRequiredMixin, generic.ListView):
    model = Alumno
    template_name = 'academics/alumno_list.html'
    context_object_name = 'alumnos'

class AlumnoCreateView(StaffRequiredMixin, generic.CreateView):
    model = Alumno
    form_class = AlumnoForm
    template_name = 'academics/alumno_form.html'
    success_url = reverse_lazy('academics:alumno_list')

class AlumnoUpdateView(StaffRequiredMixin, generic.UpdateView):
    model = Alumno
    form_class = AlumnoForm
    template_name = 'academics/alumno_form.html'
    success_url = reverse_lazy('academics:alumno_list')

class AlumnoDeleteView(StaffRequiredMixin, generic.DeleteView):
    model = Alumno
    template_name = 'academics/confirm_delete.html'
    success_url = reverse_lazy('academics:alumno_list')

    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        if self.object.inscripciones.exists():
            messages.error(request, "No se puede eliminar el alumno: tiene inscripciones activas.")
            return redirect(self.success_url)
        return super().delete(request, *args, **kwargs)

# INSCRIPCIONES
class InscripcionListView(LoginRequiredMixin, generic.ListView):
    model = Inscripcion
    template_name = 'academics/inscripcion_list.html'
    context_object_name = 'inscripciones'

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'alumno_profile') and not user.is_staff:
            return Inscripcion.objects.filter(alumno=user.alumno_profile)
        return Inscripcion.objects.all()

class InscripcionCreateView(LoginRequiredMixin, generic.CreateView):
    model = Inscripcion
    form_class = InscripcionForm
    template_name = 'academics/inscripcion_form.html'
    success_url = reverse_lazy('academics:inscripcion_list')

    def form_valid(self, form):
        user = self.request.user
        if hasattr(user, 'alumno_profile') and not user.is_staff:
            form.instance.alumno = user.alumno_profile
        return super().form_valid(form)

class InscripcionDeleteView(StaffRequiredMixin, generic.DeleteView):
    model = Inscripcion
    template_name = 'academics/confirm_delete.html'
    success_url = reverse_lazy('academics:inscripcion_list')
