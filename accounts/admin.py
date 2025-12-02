# from django.contrib import admin

# # Register your models here.
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django import forms
from .models import User

class UserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label='Contraseña', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirmación', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('dni', 'email', 'first_name', 'last_name', 'role')

    def clean_password2(self):
        p1 = self.cleaned_data.get('password1')
        p2 = self.cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Las contraseñas no coinciden')
        return p2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'] or user.dni)
        if commit:
            user.save()
        return user

class UserChangeForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('dni', 'email', 'first_name', 'last_name', 'role', 'is_active', 'is_staff', 'must_change_password')

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    add_form = UserCreationForm
    form = UserChangeForm
    model = User
    list_display = ('dni','email','first_name','last_name','role','is_active','is_staff')
    list_filter = ('role','is_active','is_staff')
    ordering = ('dni',)
    search_fields = ('dni','email','first_name','last_name')
    fieldsets = (
        (None, {'fields': ('dni','email','password')}),
        ('Información personal', {'fields': ('first_name','last_name','role','must_change_password')}),
        ('Permisos', {'fields': ('is_active','is_staff','is_superuser','groups','user_permissions')}),
        ('Fechas importantes', {'fields': ('last_login',)}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('dni','email','first_name','last_name','role','password1','password2','is_staff','is_superuser'),
        }),
    )