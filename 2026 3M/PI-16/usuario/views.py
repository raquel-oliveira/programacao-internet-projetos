
from django.shortcuts import render, redirect
from django.contrib import messages
from functools import wraps

from .forms import LoginAlunoForm, LoginAdminForm
from .models import Administrador


# ==========================================
# VERIFICAR SE O USUÁRIO ESTÁ LOGADO
# ==========================================

def matricula_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.session.get('matricula'):
            return redirect('acesso')

        return view_func(request, *args, **kwargs)

    return wrapper


# ==========================================
# VERIFICAR SE É ADMINISTRADOR
# ==========================================

def admin_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.session.get('matricula'):
            return redirect('acesso')

        if request.session.get('tipo_usuario') != 'admin':
            messages.error(
                request,
                'Você não tem permissão para acessar essa página.'
            )
            return redirect('home')

        return view_func(request, *args, **kwargs)

    return wrapper


# ==========================================
# PÁGINA DE ESCOLHA DE ACESSO
# ==========================================

def acesso(request):

    if request.session.get('matricula'):
        return redirect('home')

    return render(request, 'usuario/acesso.html')


# ==========================================
# LOGIN DO ALUNO
# ==========================================

def login_aluno(request):

    if request.session.get('matricula'):
        return redirect('home')

    if request.method == 'POST':

        form = LoginAlunoForm(request.POST)

        if form.is_valid():

            matricula = form.cleaned_data['matricula']

            request.session.cycle_key()

            request.session['matricula'] = matricula
            request.session['tipo_usuario'] = 'aluno'

            messages.success(
                request,
                'Acesso realizado com sucesso!'
            )

            return redirect('home')

    else:
        form = LoginAlunoForm()

    return render(
        request,
        'usuario/login_aluno.html',
        {'form': form}
    )


# ==========================================
# LOGIN DO ADMINISTRADOR
# ==========================================

def login_admin(request):

    if request.session.get('matricula'):
        return redirect('home')

    if request.method == 'POST':

        form = LoginAdminForm(request.POST)

        if form.is_valid():

            matricula = form.cleaned_data['matricula']
            senha = form.cleaned_data['senha']

            administrador = Administrador.objects.filter(
                matricula=matricula
            ).first()

            if administrador and administrador.verificar_senha(senha):

                request.session.cycle_key()

                request.session['matricula'] = matricula
                request.session['tipo_usuario'] = 'admin'

                messages.success(
                    request,
                    'Acesso administrativo realizado com sucesso!'
                )

                return redirect('home')

            messages.error(
                request,
                'Matrícula ou senha incorreta.'
            )

    else:
        form = LoginAdminForm()

    return render(
        request,
        'usuario/login_admin.html',
        {'form': form}
    )


# ==========================================
# LOGOUT
# ==========================================

def logout_view(request):

    request.session.flush()

    return redirect('acesso')


# ==========================================
# HOME
# ==========================================

@matricula_required
def home(request):

    matricula = request.session.get('matricula')

    return render(
        request,
        'home.html',
        {'matricula': matricula}
    )


# ==========================================
# AGENDAMENTO
# ==========================================

@matricula_required
def agendar(request):

    matricula = request.session.get('matricula')

    return render(
        request,
        'agendar.html',
        {'matricula': matricula}
    )


# ==========================================
# FAVORITOS
# ==========================================

@matricula_required
def favoritos(request):

    matricula = request.session.get('matricula')

    return render(
        request,
        'favoritos.html',
        {'matricula': matricula}
    )


# ==========================================
# PERFIL
# ==========================================

@matricula_required
def perfil(request):

    matricula = request.session.get('matricula')

    dados = {
        'matricula': matricula,
    }

    return render(
        request,
        'perfil.html',
        dados
    )


# ==========================================
# DETALHES DO LIVRO
# ==========================================

@matricula_required
def livro_detalhes(request):

    matricula = request.session.get('matricula')

    return render(
        request,
        'livro_detalhes.html',
        {'matricula': matricula}
    )
