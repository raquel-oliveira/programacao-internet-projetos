from django.db import models
from django.contrib.auth.models import User

class Evento(models.Model):
    titulo = models.CharField(max_length=150)
    data = models.DateField()
    horario = models.TimeField()
    local = models.CharField(max_length=100, default='Auditório Principal')
    descricao = models.TextField(blank=True)

    def __str__(self):
        return self.titulo

    def save(self, *args, **kwargs):
        criando = self.pk is None
        super().save(*args, **kwargs)
        # Cria 30 cadeiras automaticamente (fileiras A a E, colunas 1 a 6) ao criar um evento novo
        if criando:
            fileiras = ['A', 'B', 'C', 'D', 'E']
            for f in fileiras:
                for num in range(1, 7):
                    Cadeira.objects.create(evento=self, codigo=f"{f}{num}")

class Cadeira(models.Model):
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='cadeiras')
    codigo = models.CharField(max_length=5)
    reservada = models.BooleanField(default=False)
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.evento.titulo} - {self.codigo}"
