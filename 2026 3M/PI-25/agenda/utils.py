from .models import Calendario

NOME_PADRAO = 'Meu calendário'


def calendarios_do_usuario(usuario):
    # cria o calendário padrão na primeira vez
    if not Calendario.objects.filter(usuario=usuario).exists():
        Calendario.objects.create(usuario=usuario, nome=NOME_PADRAO)
    return Calendario.objects.filter(usuario=usuario)


def calendario_ativo(request):
    calendarios = calendarios_do_usuario(request.user)
    pk = request.GET.get('cal', request.session.get('calendario_ativo'))
    ativo = None
    if pk and str(pk).isdigit():
        # filtrar por usuário garante a RN01: ninguém ativa o calendário de outro
        ativo = calendarios.filter(pk=int(pk)).first()
    if ativo is None:
        ativo = calendarios.first()
    request.session['calendario_ativo'] = ativo.pk
    return ativo