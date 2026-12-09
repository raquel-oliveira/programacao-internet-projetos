
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.db import transaction
from django.utils import timezone

from .forms import (
    CadastroForms,
    AgendamentoForm,
    CancelamentoConsultaForm
)

from .models import Perfil, Consulta


# ==========================================
# VERIFICA SE O USUÁRIO É FUNCIONÁRIO
# ==========================================

def funcionario_required(view_func):
    return user_passes_test(
        lambda usuario: usuario.is_authenticated and usuario.is_staff,
        login_url='login'
    )(view_func)


# ==========================================
# PÁGINA INICIAL
# ==========================================

def index(request):
    return redirect('login')


# ==========================================
# LOGIN
# ==========================================

def login(request):

    if request.user.is_authenticated:

        if request.user.is_staff:
            return redirect('listar_pacientes')

        return redirect('area_paciente')

    if request.method == 'POST':

        email = request.POST.get('email', '').strip().lower()
        senha = request.POST.get('password', '')

        usuario = authenticate(
            request,
            username=email,
            password=senha
        )

        if usuario is not None:

            auth_login(request, usuario)

            if not request.POST.get('lembrar'):
                request.session.set_expiry(0)

            if usuario.is_staff:
                return redirect('listar_pacientes')

            return redirect('area_paciente')

        messages.error(request, 'E-mail ou senha incorretos.')

    return render(request, 'tarefas/tarefas.html')


# ==========================================
# LOGOUT
# ==========================================

def logout(request):
    auth_logout(request)
    return redirect('login')


# ==========================================
# CADASTRAR PACIENTES
# ==========================================

@login_required
@funcionario_required
def cadastro(request):

    if request.method == 'POST':

        form = CadastroForms(request.POST)

        if form.is_valid():

            dados = form.cleaned_data

            try:

                with transaction.atomic():

                    usuario = User.objects.create_user(
                        username=dados['email'].strip().lower(),
                        email=dados['email'].strip().lower(),
                        first_name=dados['nome'],
                        password=dados['senha'],
                    )

                    Perfil.objects.create(
                        usuario=usuario,
                        telefone=dados['telefone'],
                        cpf=dados['cpf'],
                        data_nascimento=dados['data_nascimento'],
                        rua=dados['rua'],
                        numero=dados['numero'],
                        cep=dados['cep'],
                        bairro=dados['bairro'],
                        cidade=dados['cidade'],
                    )

                messages.success(
                    request,
                    'Paciente cadastrado com sucesso!'
                )

                return redirect('listar_pacientes')

            except Exception:
                messages.error(
                    request,
                    'Não foi possível concluir o cadastro. '
                    'Verifique os dados e tente novamente.'
                )

    else:
        form = CadastroForms()

    return render(
        request,
        'tarefas/cadastro.html',
        {'form': form}
    )


# ==========================================
# LISTAR PACIENTES
# ==========================================

@login_required
@funcionario_required
def listar_pacientes(request):

    pacientes = Perfil.objects.select_related(
        'usuario'
    ).all()

    return render(
        request,
        'tarefas/listar_pacientes.html',
        {'pacientes': pacientes}
    )


# ==========================================
# ÁREA INICIAL DO PACIENTE
# ==========================================

@login_required
def area_paciente(request):

    if request.user.is_staff:
        return redirect('listar_pacientes')

    perfil = get_object_or_404(
        Perfil,
        usuario=request.user
    )

    return render(
        request,
        'tarefas/area_paciente.html',
        {'perfil': perfil}
    )


# ==========================================
# MINHAS CONSULTAS
# ==========================================

@login_required
def minhas_consultas(request):

    if request.user.is_staff:
        return redirect('listar_pacientes')

    perfil = get_object_or_404(
        Perfil,
        usuario=request.user
    )

    consultas = Consulta.objects.filter(
        paciente=perfil
    ).order_by('-data_hora')

    return render(
        request,
        'tarefas/minhas_consultas.html',
        {
            'perfil': perfil,
            'consultas': consultas
        }
    )


# ==========================================
# AGENDAR / SOLICITAR CONSULTA
# ==========================================

@login_required
def agendar_consulta(request):

    if request.user.is_staff:
        return redirect('listar_pacientes')

    perfil = get_object_or_404(
        Perfil,
        usuario=request.user
    )

    if request.method == 'POST':

        form = AgendamentoForm(request.POST)

        if form.is_valid():

            consulta = form.save(commit=False)
            consulta.paciente = perfil
            consulta.status = 'P'
            consulta.save()

            messages.success(
                request,
                'Solicitação de consulta enviada com sucesso!'
            )

            return redirect('minhas_consultas')

    else:
        form = AgendamentoForm()

    return render(
        request,
        'tarefas/agendar_consulta.html',
        {'form': form}
    )


# ==========================================
# CANCELAR CONSULTA PELO PACIENTE
# ==========================================

@login_required
def cancelar_consulta(request, consulta_id):

    if request.user.is_staff:
        return redirect('listar_pacientes')

    perfil = get_object_or_404(
        Perfil,
        usuario=request.user
    )

    consulta = get_object_or_404(
        Consulta,
        id=consulta_id,
        paciente=perfil
    )

    if request.method == 'POST':

        if consulta.status in ['P', 'A']:

            consulta.status = 'C'
            consulta.justificativa_cancelamento = (
                'Cancelada pelo próprio paciente.'
            )
            consulta.cancelada_por = None
            consulta.cancelada_em = timezone.now()

            consulta.save()

            messages.success(
                request,
                'Consulta cancelada com sucesso!'
            )

    return redirect('minhas_consultas')


# ==========================================
# SOLICITAÇÕES DE CONSULTAS
# ==========================================

@login_required
@funcionario_required
def solicitacoes_consultas(request):

    consultas = Consulta.objects.filter(
        status='P'
    ).select_related(
        'paciente__usuario'
    ).order_by('data_hora')

    return render(
        request,
        'tarefas/solicitacoes_consultas.html',
        {'consultas': consultas}
    )


# ==========================================
# CONFIRMAR SOLICITAÇÃO
# ==========================================

@login_required
@funcionario_required
def confirmar_consulta(request, consulta_id):

    consulta = get_object_or_404(
        Consulta,
        id=consulta_id,
        status='P'
    )

    if request.method == 'POST':

        consulta.status = 'A'
        consulta.save(update_fields=['status'])

        messages.success(
            request,
            'Consulta confirmada com sucesso!'
        )

    return redirect('solicitacoes_consultas')


# ==========================================
# CONSULTAS AGENDADAS
# ==========================================

@login_required
@funcionario_required
def consultas_agendadas(request):

    consultas = Consulta.objects.filter(
        status='A'
    ).select_related(
        'paciente__usuario'
    ).order_by('data_hora')

    return render(
        request,
        'tarefas/consultas_agendadas.html',
        {'consultas': consultas}
    )


# ==========================================
# CANCELAR CONSULTA PELO FUNCIONÁRIO
# ==========================================

@login_required
@funcionario_required
def cancelar_consulta_funcionario(request, consulta_id):

    consulta = get_object_or_404(
        Consulta,
        id=consulta_id,
        status='A'
    )

    if request.method == 'POST':

        form = CancelamentoConsultaForm(request.POST)

        if form.is_valid():

            consulta.status = 'C'

            consulta.justificativa_cancelamento = (
                form.cleaned_data['justificativa_cancelamento']
            )

            consulta.cancelada_por = request.user
            consulta.cancelada_em = timezone.now()

            consulta.save()

            messages.success(
                request,
                'Consulta cancelada e justificativa registrada!'
            )

            return redirect('consultas_agendadas')

    else:
        form = CancelamentoConsultaForm()

    return render(
        request,
        'tarefas/cancelar_consulta_funcionario.html',
        {
            'consulta': consulta,
            'form': form
        }
    )


# ==========================================
# CONSULTAS CANCELADAS
# ==========================================

@login_required
@funcionario_required
def consultas_canceladas(request):

    consultas = Consulta.objects.filter(
        status='C'
    ).select_related(
        'paciente__usuario',
        'cancelada_por'
    ).order_by('-cancelada_em')

    return render(
        request,
        'tarefas/consultas_canceladas.html',
        {'consultas': consultas}
    )
