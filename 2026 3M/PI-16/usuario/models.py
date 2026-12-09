
from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.core.validators import RegexValidator


class Administrador(models.Model):

    matricula = models.CharField(
        max_length=14,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{8,14}$',
                message='A matrícula deve conter de 8 a 14 números.'
            )
        ],
        verbose_name='Matrícula'
    )

    senha = models.CharField(
        max_length=128,
        verbose_name='Senha'
    )

    criado_em = models.DateTimeField(auto_now_add=True)

    def definir_senha(self, senha):
        self.senha = make_password(senha)

    def verificar_senha(self, senha):
        return check_password(senha, self.senha)

    def __str__(self):
        return self.matricula

    class Meta:
        verbose_name = 'Administrador'
        verbose_name_plural = 'Administradores'
