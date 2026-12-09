from datetime import datetime, timedelta

from django.utils import timezone

from agenda.models import Evento, Tarefa
from usuarios.models import ConfiguracaoUsuario

from .models import ConfiguracaoNotificacao, Notificacao


def _config_do_usuario(usuario):
    config_usuario, _ = ConfiguracaoUsuario.objects.get_or_create(usuario=usuario)
    config, _ = ConfiguracaoNotificacao.objects.get_or_create(
        configuracao_usuario=config_usuario
    )
    return config


def agendar_lembrete(compromisso):
    """Recria o lembrete pendente de um compromisso, conforme o que o usuário escolheu nele."""

    # 1) Descarta lembretes pendentes antigos (o horário pode ter mudado).
    compromisso.notificacoes.filter(status=Notificacao.Status.PENDENTE).delete()

    # 2) Casos em que não há o que agendar
    if not compromisso.notificar or not compromisso.antecedencia_notificacao:
        return None
    if getattr(compromisso, 'concluida', False):   # tarefa já concluída
        return None

    inicio = timezone.make_aware(
        datetime.combine(compromisso.data, compromisso.horario)
    )
    agora = timezone.now()
    if inicio <= agora:                            # compromisso já começou
        return None

    config = _config_do_usuario(compromisso.usuario)

    # 3) Se o aviso ideal já passou, mas o compromisso ainda não, avisa agora
    data_envio = max(
        inicio - timedelta(minutes=compromisso.antecedencia_notificacao),
        agora,
    )

    return Notificacao.objects.create(
        compromisso=compromisso,
        configuracao=config,
        data_envio=data_envio,
        mensagem=(
            f'Lembrete: "{compromisso.titulo}" '
            f'em {compromisso.data:%d/%m} às {compromisso.horario:%H:%M}.'
        ),
    )


def reagendar_usuario(usuario):
    """Refaz os lembretes de todos os compromissos futuros do usuário."""
    hoje = timezone.localdate()
    for modelo in (Evento, Tarefa):
        for compromisso in modelo.objects.filter(usuario=usuario, data__gte=hoje):
            agendar_lembrete(compromisso)
            
            
def vencidas_do_usuario(usuario, calendario=None):
    """Lembretes cujo horário já chegou (os cancelados ficam de fora)."""
    consulta = Notificacao.objects.filter(
        compromisso__usuario=usuario,
        data_envio__lte=timezone.now(),
    ).exclude(status=Notificacao.Status.CANCELADA)
    if calendario is not None:
        consulta = consulta.filter(compromisso__calendario=calendario)
    return consulta


def lembretes_do_calendario(usuario, calendario):
    """Todos os lembretes (já chegaram ou ainda vão chegar) de um calendário."""
    return Notificacao.objects.filter(
        compromisso__usuario=usuario,
        compromisso__calendario=calendario,
    ).exclude(status=Notificacao.Status.CANCELADA).select_related('compromisso')