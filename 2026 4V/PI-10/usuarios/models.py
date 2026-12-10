
from django.db import models

class Cadastro(models.Model):

    TIPOS_USUARIO = [
        ('aluno', 'Aluno'),
        ('professor', 'Professor'),
    ]

    nome = models.CharField(max_length=64)
    email = models.EmailField(max_length=150, unique=True)
    senha = models.CharField(max_length=128)

    tipo_usuario = models.CharField(
        max_length=10,
        choices=TIPOS_USUARIO
    )

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
