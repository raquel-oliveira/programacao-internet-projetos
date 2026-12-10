from django.db import models

# Create your models here.
class Usuario(models.Model):
    class TipoUsuario(models.TextChoices):
        Cliente = 'Cl', 'Cliente'
        Tecnico = 'TI', 'Técnico'

    nome = models.CharField()
    matricula = models.CharField(max_length=14, unique=True)
    email = models.EmailField()
    senha = models.CharField()
    tipo = models.CharField(max_length=2, choices=TipoUsuario.choices, default=TipoUsuario.Cliente)

    def __str__(self):
        return self.nome