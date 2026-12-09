from django.db.models import Q
from .models import VinculoResponsavel
from .servicos import conta_ativa, eh_menor


def meu_saldo(request):
    u = request.user
    if not u.is_authenticated:
        return {}
    menor = eh_menor(u)
    vinculado = VinculoResponsavel.objects.filter(
        Q(responsavel=u) | Q(email_responsavel__iexact=u.email or '-')).exists()
    return {
        'menor': menor,
        'conta_restrita': not conta_ativa(u),
        # o painel parental so aparece para menores e para quem e (ou foi convidado como) responsavel
        'mostrar_parental': menor or vinculado,
        'alertas_nao_lidos': u.alertas.filter(lida=False).count(),
    }
