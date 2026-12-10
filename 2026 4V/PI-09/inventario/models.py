from django.db import models
from django.conf import settings


class Material(models.Model):
    TIPO_CHOICES = [
        ('consumivel', 'Consumível'),
        ('permanente', 'Permanente'),
    ]

    nome = models.CharField(max_length=150)
    codigo = models.CharField(max_length=50, unique=True)
    categoria = models.CharField(max_length=100, blank=True)
    quantidade = models.PositiveIntegerField(default=0)
    estoque_minimo = models.PositiveIntegerField(default=0)
    localizacao = models.CharField(max_length=150, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='consumivel')
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nome']
        verbose_name = 'Material'
        verbose_name_plural = 'Materiais'

    def __str__(self):
        return f"{self.nome} ({self.codigo})"


class Movimentacao(models.Model):
    TIPO_CHOICES = [
        ('entrada', 'Entrada'),
        ('retirada', 'Retirada'),
        ('emprestimo', 'Empréstimo'),
        ('devolucao', 'Devolução'),
    ]

    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='movimentacoes')
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    quantidade = models.PositiveIntegerField()
    data = models.DateField()
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='movimentacoes'
    )
    requisitante = models.CharField(max_length=150, blank=True)
    matricula = models.CharField(max_length=50, blank=True)
    setor = models.CharField(max_length=100, blank=True)
    observacao = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data', '-id']
        verbose_name = 'Movimentação'
        verbose_name_plural = 'Movimentações'

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.material.nome} ({self.quantidade})"


class Emprestimo(models.Model):
    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='emprestimos')
    usuario_nome = models.CharField(max_length=150)
    matricula = models.CharField(max_length=50)
    data_emprestimo = models.DateField()
    data_prevista = models.DateField()
    data_devolucao = models.DateField(null=True, blank=True)
    devolvido = models.BooleanField(default=False)
    registrado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    class Meta:
        ordering = ['-data_emprestimo', '-id']
        verbose_name = 'Empréstimo'
        verbose_name_plural = 'Empréstimos'

    def __str__(self):
        return f"{self.material.nome} - {self.usuario_nome} ({self.matricula})"