from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

from .forms import CadastroForms, LoginForms


def login(request):
    form = LoginForms(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        username = form.cleaned_data['username'].strip().lower()
        password = form.cleaned_data['password']

        usuario = authenticate(
            request,
            username=username,
            password=password,
        )

        if usuario is not None:
            auth_login(request, usuario)
            return redirect('inicio')

        form.add_error(None, 'E-mail ou senha inválidos.')

    return render(request, 'usuarios/login.html', {'form': form})


def cadastro(request):
    form = CadastroForms(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        dados = form.cleaned_data

        User.objects.create_user(
            username=dados['email'],
            email=dados['email'],
            first_name=dados['nome'],
            password=dados['senha'],
        )

        return redirect('login')

    return render(request, 'usuarios/cadastro.html', {'form': form})


def inicio(request):
    return render(request, 'tarefas/dashboard.html')