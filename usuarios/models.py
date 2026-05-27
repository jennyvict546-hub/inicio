from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):

    ROLES = (
        ('alumno', 'Alumno'),
        ('padre', 'Padre'),
        ('administrativo', 'Administrativo'),
        ('directivo', 'Directivo'),
    )

    ESTADOS = (
        ('activo', 'Activo'),
        ('suspendido', 'Suspendido'),
    )

    rol = models.CharField(
        max_length=20,
        choices=ROLES
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='activo'
    )

    matricula = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    pagos_al_corriente = models.BooleanField(default=True)

    laborando = models.BooleanField(default=True)