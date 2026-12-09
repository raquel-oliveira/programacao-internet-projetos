from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.models import User
from django.core.cache import cache
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import CadastroForms
from .models import Perfil
from financeira.models import VinculoResponsavel
from financeira.servicos import enviar_convite_responsavel


MAX_TENTATIVAS = 5          # falhas seguidas antes de bloquear
BLOQUEIO_SEGUNDOS = 15 * 60  # tempo de bloqueio (em segundos)


def _chave_tentativas(request, username):
    # o bloqueio vale para a combinacao IP + e-mail, para que um desconhecido
    # nao consiga trancar a conta de outra pessoa de qualquer lugar
    ip = request.META.get('REMOTE_ADDR', '')
    return f'login_falhas:{ip}:{username}'


def login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    proximo = request.POST.get('next') or request.GET.get('next') or ''

    if request.method == 'POST':
        # o "usuario" do sistema e o proprio e-mail informado no cadastro
        username = request.POST.get('username', '').strip().lower()
        password = request.POST.get('password', '')
        chave = _chave_tentativas(request, username)
        tentativas = cache.get(chave, 0)
        if tentativas >= MAX_TENTATIVAS:
            messages.error(request, 'Muitas tentativas inválidas. Tente novamente em 15 minutos.')
            return render(request, 'usuarios/login.html', {'next': proximo})
        user = auth.authenticate(request, username=username, password=password)

        if user is not None:
            cache.delete(chave)
            auth.login(request, user)
            if not request.POST.get('lembrar'):
                request.session.set_expiry(0)  # expira ao fechar o navegador
            destino_seguro = url_has_allowed_host_and_scheme(
                proximo, allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            )
            return redirect(proximo if proximo and destino_seguro else 'dashboard')

        cache.set(chave, tentativas + 1, BLOQUEIO_SEGUNDOS)
        messages.error(request, 'E-mail ou senha inválidos.')

    return render(request, 'usuarios/login.html', {'next': proximo})


def cadastro(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = CadastroForms(request.POST)
        if form.is_valid():
            dados = form.cleaned_data
            User.objects.create_user(   # create_user criptografa a senha
                username=dados['email'],
                email=dados['email'],
                first_name=dados['nome'],
                password=dados['senha'],
            )
            novo=User.objects.get(username=dados['email'])
            Perfil.objects.create(usuario=novo, nascimento=dados['nascimento'], email_responsavel=dados.get('email_responsavel',''))
            if dados.get('email_responsavel'):
                vinculo, _ = VinculoResponsavel.objects.get_or_create(jovem=novo,email_responsavel=dados['email_responsavel'].strip().lower())
                if not enviar_convite_responsavel(request, vinculo):
                    messages.warning(request, 'A conta foi criada, mas não foi possível enviar o convite. O jovem poderá gerar outro na tela Responsável.')
            messages.success(request, 'Conta criada com sucesso! Faça login para continuar.')
            return redirect('login')
    else:
        form = CadastroForms()

    return render(request, 'usuarios/cadastro.html', {'form': form})


@require_POST
def logout(request):
    auth.logout(request)
    messages.success(request, 'Você saiu do sistema.')
    return redirect('login')


@login_required
def configuracoes(request):
    """Dados da conta: alterar o nome e a senha."""
    form_senha = PasswordChangeForm(request.user)
    for campo in form_senha.fields.values():
        campo.widget.attrs['class'] = 'form-control'
    if request.method == 'POST':
        if request.POST.get('acao') == 'nome':
            nome = request.POST.get('nome', '').strip()
            if nome and len(nome) <= 150:
                request.user.first_name = nome
                request.user.save(update_fields=['first_name'])
                messages.success(request, 'Nome atualizado.')
                return redirect('configuracoes')
            messages.error(request, 'Informe um nome válido (até 150 caracteres).')
        elif request.POST.get('acao') == 'senha':
            form_senha = PasswordChangeForm(request.user, request.POST)
            for campo in form_senha.fields.values():
                campo.widget.attrs['class'] = 'form-control'
            if form_senha.is_valid():
                user = form_senha.save()
                auth.update_session_auth_hash(request, user)  # mantem o usuario logado
                messages.success(request, 'Senha alterada com sucesso.')
                return redirect('configuracoes')
        elif request.POST.get('acao') == 'excluir':
            if (request.POST.get('confirmacao') == 'EXCLUIR'
                    and request.user.check_password(request.POST.get('senha', ''))):
                usuario = request.user
                auth.logout(request)
                usuario.delete()
                messages.success(request, 'Conta e dados associados foram excluídos.')
                return redirect('login')
            messages.error(request, 'Para excluir a conta, confirme a senha e digite EXCLUIR.')
    return render(request, 'usuarios/configuracoes.html', {
        'form_senha': form_senha, 'perfil': getattr(request.user, 'perfil', None)})
