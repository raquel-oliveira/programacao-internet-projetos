from django.conf import settings
from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=50, unique=True)
    descricao = models.TextField(blank=True, null=True)
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Tarefa(models.Model):
    PRIORIDADES = [
        ("B", "Baixa"),
        ("M", "Média"),
        ("A", "Alta"),
    ]
    STATUS = [
        ("P", "Pendente"),
        ("EA", "Em andamento"),
        ("C", "Concluída"),
    ]

    # Cada tarefa pertence a um usuario (cada um ve apenas as suas)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tarefas",
    )
    titulo = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    prazo = models.DateField(null=True, blank=True)
    prioridade = models.CharField(max_length=2, choices=PRIORIDADES, default="M")
    status = models.CharField(max_length=2, choices=STATUS, default="P")
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="tarefas",
    )
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criada_em']

    def __str__(self):
        return self.titulo

    def concluir(self):
        self.status = "C"
        self.save(update_fields=["status"])
