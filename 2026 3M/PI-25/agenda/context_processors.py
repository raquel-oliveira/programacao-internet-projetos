# from .models import Tarefa


# def tarefas_pendentes(request):
#     """Entrega as tarefas pendentes do usuário logado ao menu lateral."""
#     if not request.user.is_authenticated:
#         return {}
#     pendentes = Tarefa.objects.filter(usuario=request.user, concluida=False)[:8]
#     return {'tarefas_pendentes': pendentes}

from .models import Tarefa
from .utils import calendario_ativo, calendarios_do_usuario


def tarefas_pendentes(request):
    """Entrega calendários e tarefas pendentes ao menu lateral."""
    if not request.user.is_authenticated:
        return {}
    ativo = calendario_ativo(request)
    pendentes = Tarefa.objects.filter(
        usuario=request.user, calendario=ativo, concluida=False)[:8]
    return {
        'calendarios': calendarios_do_usuario(request.user),
        'calendario_ativo': ativo,
        'tarefas_pendentes': pendentes,
    }