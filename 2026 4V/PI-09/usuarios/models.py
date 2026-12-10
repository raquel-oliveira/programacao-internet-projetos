from django.db import models
from django.contrib.auth.models import User


class PerfilUsuario(models.Model):
    TIPO_CHOICES = [
        ('administrador', 'Administrador'),
        ('professor', 'Professor'),
        ('tecnico', 'Técnico'),
        ('aluno', 'Aluno'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    matricula = models.CharField(max_length=50, unique=True)
    tipo_usuario = models.CharField(max_length=20, choices=TIPO_CHOICES, default='aluno')

    class Meta:
        verbose_name = 'Perfil de Usuário'
        verbose_name_plural = 'Perfis de Usuários'

    def __str__(self):
        return f"{self.user.first_name or self.user.username} ({self.matricula})"


# Atalhos para que {{ usuario.matricula }} e {{ usuario.get_tipo_usuario_display }}
# funcionem diretamente no template usuarios.html
User.add_to_class('matricula', property(lambda self: self.perfil.matricula if hasattr(self, 'perfil') else ''))
User.add_to_class('get_tipo_usuario_display', lambda self: self.perfil.get_tipo_usuario_display() if hasattr(self, 'perfil') else 'Administrador')