from django.db import models
from django.contrib.auth.models import User

class Rol(models.Model):
    ROLES = [
        ('admin', 'Administrador'),
        ('editor', 'Editor'),
        ('lector', 'Lector'),
    ]
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    rol = models.CharField(max_length=10, choices=ROLES, default='lector')

    def __str__(self):
        return f"{self.usuario.username} - {self.rol}"
