
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Categoria(models.Model):
    nome = models.CharField(max_length=50, unique=True)
    descricao = models.TextField(blank=True, null=True)
    criada_em = models.DateTimeField(
        auto_now_add=True,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.nome


class Agendamento(models.Model):
    nome_responsavel = models.CharField(
        max_length=100,
        verbose_name="Nome do Responsável",
        null=True,
        blank=True
    )

    matricula = models.CharField(
        max_length=20,
        verbose_name="Matrícula",
        null=True,
        blank=True
    )

    data = models.DateField(
        verbose_name="Data da Reserva",
        null=True,
        blank=True
    )

    hora_inicio = models.TimeField(
        verbose_name="Hora de Início",
        null=True,
        blank=True
    )

    hora_fim = models.TimeField(
        verbose_name="Hora de Término",
        null=True,
        blank=True
    )

    quantidade_pessoas = models.IntegerField(
        validators=[
            MinValueValidator(3),
            MaxValueValidator(7)
        ],
        verbose_name="Quantidade de Pessoas (3 a 7)",
        null=True,
        blank=True
    )

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f"{self.nome_responsavel} - {self.data} "
            f"({self.hora_inicio} às {self.hora_fim})"
        )
