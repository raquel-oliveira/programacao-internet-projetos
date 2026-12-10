from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import PerfilUsuario


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        usuario = authenticate(request, username=username, password=password)

        if usuario is not None:
            login(request, usuario)
            return redirect('dashboard')

        messages.error(request, 'Usuário ou senha incorretos.')

    return render(request, 'usuarios/login.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('dashboard')


@login_required(login_url='login')
def usuarios_view(request):
    if request.method == 'POST':
        nome = request.POST.get('nome', '').strip()
        matricula = request.POST.get('matricula', '').strip()
        tipo_usuario = request.POST.get('tipo_usuario', '').strip()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Este login já está em uso.')
        elif PerfilUsuario.objects.filter(matricula=matricula).exists():
            messages.error(request, 'Esta matrícula já está cadastrada.')
        else:
            novo_user = User.objects.create_user(
                username=username,
                password=password,
                first_name=nome,
                is_staff=(tipo_usuario == 'administrador'),
            )
            PerfilUsuario.objects.create(
                user=novo_user,
                matricula=matricula,
                tipo_usuario=tipo_usuario,
            )
            messages.success(request, f'Usuário "{nome}" cadastrado com sucesso!')
            return redirect('usuarios')

    usuarios = User.objects.select_related('perfil').all().order_by('first_name', 'username')
    return render(request, 'usuarios/usuarios.html', {'usuarios': usuarios})