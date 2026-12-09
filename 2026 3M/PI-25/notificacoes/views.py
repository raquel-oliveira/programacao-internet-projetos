from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from agenda.utils import calendario_ativo

from .servicos import lembretes_do_calendario, vencidas_do_usuario


@login_required
def notificacoes(request):
    cal = calendario_ativo(request)
    lembretes = lembretes_do_calendario(request.user, cal).order_by('data_envio')
    return render(request, 'notificacoes/notificacoes.html',
                  {'lembretes': lembretes, 'agora': timezone.now()})


@login_required
@require_POST
def marcar_lidas(request):
    cal = calendario_ativo(request)
    vencidas_do_usuario(request.user, cal).filter(lida=False).update(lida=True)
    return redirect('notificacoes')