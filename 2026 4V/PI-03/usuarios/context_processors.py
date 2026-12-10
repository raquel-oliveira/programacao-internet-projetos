from .models import Usuario

def usuario_logado(request):
    usuario_id = request.session.get('usuario_id')
    usuario = Usuario.objects.filter(id=usuario_id).first() if usuario_id else None
    return {'usuario': usuario}