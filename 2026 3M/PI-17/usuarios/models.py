
from django.db import models
from django.conf import settings


class Categoria(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="categorias",
        null=True,
        blank=True
    )
    nome = models.CharField(max_length=50)
    descricao = models.TextField(blank=True, null=True)
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["nome"]
        constraints = [
            models.UniqueConstraint(
                fields=["usuario", "nome"],
                name="categoria_nome_por_usuario"
            )
        ]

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

    titulo = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    prazo = models.DateField(null=True, blank=True)
    prioridade = models.CharField(
        max_length=2,
        choices=PRIORIDADES,
        default="M"
    )
    status = models.CharField(
        max_length=2,
        choices=STATUS,
        default="P"
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="tarefas"
    )
    criada_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo


class SessaoEstudo(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="sessoes_estudo"
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="sessoes_estudo"
    )
    duracao_segundos = models.PositiveIntegerField()
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criada_em"]

    def __str__(self):
        return f"Sessão de {self.usuario}"
