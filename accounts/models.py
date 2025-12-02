# from django.db import models

# # Create your models here.

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.db import models

class UserRoles(models.TextChoices):
    ADMIN = 'ADMIN', 'Administrador'
    ALUMNO = 'ALUMNO', 'Alumno'
    INVITADO = 'INVITADO', 'Invitado'
    PRECEPTOR = 'PRECEPTOR', 'Preceptor'
    DOCENTE = 'DOCENTE', 'Docente'

class UserManager(BaseUserManager):
    def create_user(self, dni: str, email: str, password: str | None = None, role: str = UserRoles.INVITADO, **extra_fields):
        if not dni:
            raise ValueError('El DNI es obligatorio')
        if not email:
            raise ValueError('El email es obligatorio')
        email = self.normalize_email(email)
        user = self.model(dni=dni, email=email, role=role, **extra_fields)
        if password is None:
            password = dni
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, dni: str, email: str, password: str | None = None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', UserRoles.ADMIN)
        if password is None:
            password = dni
        return self.create_user(dni=dni, email=email, password=password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    dni = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=150, blank=True)
    last_name = models.CharField(max_length=150, blank=True)
    role = models.CharField(max_length=20, choices=UserRoles.choices, default=UserRoles.INVITADO)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    must_change_password = models.BooleanField(default=True)

    USERNAME_FIELD = 'dni'
    REQUIRED_FIELDS = ['email']

    objects = UserManager()

    def __str__(self) -> str:
        return f"{self.dni} - {self.get_full_name()}"

    def get_full_name(self) -> str:
        return f"{self.first_name} {self.last_name}".strip()