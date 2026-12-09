from django.db.models.signals import post_save
from django.dispatch import receiver

from agenda.models import Evento, Tarefa

from .servicos import agendar_lembrete


@receiver(post_save, sender=Evento)
@receiver(post_save, sender=Tarefa)
def gerar_lembrete(sender, instance, **kwargs):
    agendar_lembrete(instance)