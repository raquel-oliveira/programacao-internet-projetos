from agenda.utils import calendario_ativo

from .servicos import vencidas_do_usuario


def notificacoes_nao_lidas(request):
    if not request.user.is_authenticated:
        return {}
    cal = calendario_ativo(request)
    total = vencidas_do_usuario(request.user, cal).filter(lida=False).count()
    return {'notificacoes_nao_lidas': total}