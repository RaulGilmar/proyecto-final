# accounts/views.py
from django.contrib.auth import logout
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.contrib import messages
from django.views.decorators.http import require_GET

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'

    def form_valid(self, form):
        # deja que LoginView haga su trabajo (autentica y crea la session)
        super().form_valid(form)
        user = self.request.user

        # Si debe cambiar la contraseña, lo mando ahí
        if getattr(user, 'must_change_password', False):
            messages.info(self.request, "Debes cambiar tu contraseña antes de continuar.")
            return redirect('password_change')

        # Redirecciones según rol
        if user.is_superuser:
            return redirect('/admin/')

        if user.is_staff:
            return redirect('academics:carrera_list')

        if hasattr(user, 'alumno_profile'):
            return redirect('academics:inscripcion_list')

        # Si no encaja en nada → home
        return redirect('home')


class CustomPasswordChangeView(PasswordChangeView):
    template_name = 'registration/password_change_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        resp = super().form_valid(form)
        user = self.request.user
        user.must_change_password = False
        user.save(update_fields=['must_change_password'])
        return resp


# Logout simple que acepta GET (útil para desarrollo)
@require_GET
def logout_view(request):
    """
    Cierra la sesión y redirige al login.
    Usamos GET porque desde los templates estás llamando al enlace con href.
    """
    logout(request)
    return redirect('login')
