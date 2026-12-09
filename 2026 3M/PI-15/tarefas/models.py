
from django.db import models
from django.conf import settings


class Categoria(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    nome = models.CharField(max_length=50)
    descricao = models.TextField(blank=True, null=True)
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'nome'],
                name='categoria_nome_por_usuario'
            )
        ]
    def __str__(self):
        return self.nome


class Tarefa(models.Model):
    PRIORIDADES = [
        ('B', 'Baixa'),
        ('M', 'Média'),
        ('A', 'Alta'),
    ]

    STATUS = [
        ('P', 'Pendente'),
        ('E', 'Em andamento'),
        ('C', 'Concluída'),
    ]

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    titulo = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)

    prioridade = models.CharField(
        max_length=10,
        choices=PRIORIDADES,
        default='M'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default='P'
    )

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name='tarefas'
    )

    prazo = models.DateTimeField(blank=True, null=True)

    cliente = models.ForeignKey(
        'Cliente',
        on_delete=models.PROTECT,
        related_name='tarefas',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.titulo


class Cliente(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    nome = models.CharField(max_length=150)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=20, blank=True)
    cpf_cnpj = models.CharField(max_length=18, blank=True)
    endereco = models.CharField(max_length=200, blank=True)
    observacoes = models.TextField(blank=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
