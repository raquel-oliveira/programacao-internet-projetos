from django.db import models


class Emprestimo(models.Model):
    data_saida = models.DateField()
    tipo_material = models.CharField(max_length=150)
    matricula_estudante = models.CharField(max_length=30)
    matricula_bolsista = models.CharField(max_length=30)
    data_devolucao = models.DateField(null=True, blank=True)
    estado_devolucao = models.CharField(
        max_length=50, blank=True, null=True
    )

    def __str__(self):
        return self.tipo_material