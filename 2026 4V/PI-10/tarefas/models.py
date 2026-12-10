from django.conf import settings
from django.db import models
from django.utils import timezone


class Avaliacao(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)

    professor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='avaliacoes_criadas',
    )

    inicio = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Data de início',
    )

    fim = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Data de encerramento',
    )

    criada_em = models.DateTimeField(auto_now_add=True)
    atualizada_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-inicio']

    def __str__(self):
        return self.titulo

    @property
    def esta_aberta(self):
        agora = timezone.now()

        inicio_valido = (
            self.inicio is None or self.inicio <= agora
        )

        fim_valido = (
            self.fim is None or self.fim >= agora
        )

        return inicio_valido and fim_valido


class Questao(models.Model):
    class Tipo(models.TextChoices):
        ABERTA = 'aberta', 'Resposta aberta'
        ALTERNATIVA = 'alternativa', 'Múltipla escolha'

    avaliacao = models.ForeignKey(
        Avaliacao,
        on_delete=models.CASCADE,
        related_name='questoes',
    )
    enunciado = models.TextField()
    tipo = models.CharField(
        max_length=12,
        choices=Tipo.choices,
        default=Tipo.ABERTA,
    )
    pontuacao = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=1,
    )

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.enunciado[:80]


class Alternativa(models.Model):
    questao = models.ForeignKey(
        Questao,
        on_delete=models.CASCADE,
        related_name='alternativas',
    )
    texto = models.CharField(max_length=255)
    correta = models.BooleanField(default=False)

    def __str__(self):
        return self.texto


class Resposta(models.Model):
    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='respostas_avaliacao',
    )
    questao = models.ForeignKey(
        Questao,
        on_delete=models.CASCADE,
        related_name='respostas',
    )
    texto = models.TextField(blank=True)
    alternativa = models.ForeignKey(
        Alternativa,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='respostas',
    )
    enviada_em = models.DateTimeField(auto_now_add=True)
    atualizada_em = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['aluno', 'questao'],
                name='resposta_unica_por_aluno_e_questao',
            ),
        ]

    def __str__(self):
        return f'{self.aluno} - {self.questao}'
