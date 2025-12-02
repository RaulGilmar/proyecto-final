# accounts/signals.py
from django.dispatch import receiver
from django.db.models.signals import post_save
from django.conf import settings
from .models import User
from academics.models import Alumno
from django.core.exceptions import ObjectDoesNotExist

@receiver(post_save, sender=User)
def crear_alumno_si_es_alumno(sender, instance, created, **kwargs):
    # Si es nuevo usuario y rol ALUMNO, crear perfil Alumno si no existe
    if created and instance.role == 'ALUMNO':
        # generar legajo provisional: dni (o otro esquema)
        legajo = getattr(instance, 'dni', None) or f"LEG-{instance.pk}"
        Alumno.objects.get_or_create(user=instance, defaults={'legajo': legajo})
