def usuarioClasse(request):
    usuario = request.user
    verificarLider = not usuario.is_staff
    return {"verificarLider" : verificarLider}