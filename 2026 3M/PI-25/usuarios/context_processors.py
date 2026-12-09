
from .models import ConfiguracaoUsuario


def tema_usuario(request):

    if request.user.is_authenticated:

        tema = ConfiguracaoUsuario.objects.filter(
            usuario=request.user
        ).values_list('tema', flat=True).first()

        return {'tema_usuario': tema or 'claro'}

    return {'tema_usuario': 'claro'}
