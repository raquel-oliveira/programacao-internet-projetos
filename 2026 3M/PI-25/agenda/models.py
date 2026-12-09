from django.conf import settings
from django.db import models
from django.utils import timezone

ANTECEDENCIAS = [
    (5, '5 minutos antes'),
    (10, '10 minutos antes'),
    (15, '15 minutos antes'),
    (30, '30 minutos antes'),
    (60, '1 hora antes'),
    (120, '2 horas antes'),
    (180, '3 horas antes'),
    (360, '6 horas antes'),
    (720, '12 horas antes'),
    (1440, '1 dia antes'),
    (2880, '2 dias antes'),
    (10080, '1 semana antes'),
]

class Calendario(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='calendarios',
    )
    nome = models.CharField(max_length=40)

    class Meta:
        ordering = ['id']
        constraints = [
            models.UniqueConstraint(fields=['usuario', 'nome'],
                                    name='calendario_unico_por_usuario'),
        ]

    def __str__(self):
        return self.nome

class Compromisso(models.Model):

    class Prioridade(models.TextChoices):
        BAIXA = 'BAIXA', 'Baixa'
        MEDIA = 'MEDIA', 'Média'
        ALTA = 'ALTA', 'Alta'

    # Um usuário possui vários compromissos (RN01: cada um vê só os seus)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='compromissos',
    )

    calendario = models.ForeignKey(
        Calendario,
        on_delete=models.CASCADE,
        related_name='compromissos',
        null=True, blank=True,   # null só para não quebrar os dados que já existem
    )    

    # RN02: título, data e horário são obrigatórios
    titulo = models.CharField(max_length=60)
    descricao = models.TextField(blank=True)
    data = models.DateField()
    horario = models.TimeField()
    prioridade = models.CharField(
        max_length=10,
        choices=Prioridade.choices,
        default=Prioridade.MEDIA,
    )
    notificar = models.BooleanField(default=False)
    antecedencia_notificacao = models.PositiveIntegerField(
        choices=ANTECEDENCIAS,
        null=True, blank=True,
    )    

    class Meta:
        ordering = ['data', 'horario']

    def __str__(self):
        return f'{self.titulo} ({self.data:%d/%m/%Y} {self.horario:%H:%M})'
    
class Evento(Compromisso):

    class Meta:
        verbose_name = 'Evento'
        verbose_name_plural = 'Eventos'
        
class Tarefa(Compromisso):

    # RF06: marcar como concluída mantendo o histórico
    concluida = models.BooleanField(default=False)
    data_conclusao = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = 'Tarefa'
        verbose_name_plural = 'Tarefas'

    def concluir(self):
        self.concluida = True
        self.data_conclusao = timezone.now()
        self.save(update_fields=['concluida', 'data_conclusao'])

    def reabrir(self):
        self.concluida = False
        self.data_conclusao = None
        self.save(update_fields=['concluida', 'data_conclusao'])
        
class SubTarefa(models.Model):

    # Composição: se a tarefa for apagada, as subtarefas também são
    tarefa = models.ForeignKey(
        Tarefa,
        on_delete=models.CASCADE,
        related_name='subtarefas',
    )
    titulo = models.CharField(max_length=60)
    concluida = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Subtarefa'
        verbose_name_plural = 'Subtarefas'

    def __str__(self):
        return self.titulo