from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from django.contrib import messages
from django.shortcuts import redirect, render

from django.http import JsonResponse

from notificacoes.models import ConfiguracaoNotificacao

from .forms import CadastroForm, FotoPerfilForm
from .models import ConfiguracaoUsuario


# Create your views here.
@login_required
def usuarios(request):
    return render (request, 'usuarios/usuario.html')

def login(request):
    if request.user.is_authenticated:
        return redirect('inicio')
    erro = ''
    email = ''
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        senha = request.POST.get('password', '')
        if not email or not senha:
            erro = 'Informe e-mail e senha.'
        else:
            usuario = authenticate(request, username=email, password=senha)
            if usuario is None:
                erro = 'E-mail ou senha incorretos.'
            else:
                auth_login(request, usuario)
                return redirect('inicio')

    return render(request, 'usuarios/login.html', {'erro': erro, 'email': email})

def cadastro(request):
    if request.user.is_authenticated:
        return redirect('inicio')
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            # Cada usuário nasce com suas configurações (relação 1 para 1)
            config = ConfiguracaoUsuario.objects.create(usuario=usuario)
            ConfiguracaoNotificacao.objects.create(configuracao_usuario=config)
            messages.success(request, 'Conta criada! Entre com seu e-mail e senha.')
            return redirect('login')
    else:
        form = CadastroForm()

    return render(request, 'usuarios/cadastro.html', {'form': form})

@require_POST
def logout(request):
    auth_logout(request)
    return redirect('login')


@login_required
@require_POST
def salvar_tema(request):

    tema = request.POST.get('tema')

    # Verifica se o tema recebido é válido
    if tema not in ['claro', 'escuro']:
        return JsonResponse(
            {'erro': 'Tema inválido.'},
            status=400
        )

    # Busca as configurações do usuário
    configuracao, criada = ConfiguracaoUsuario.objects.get_or_create(
        usuario=request.user
    )

    # Salva o tema escolhido
    configuracao.tema = tema
    configuracao.save()

    return JsonResponse({
        'sucesso': True,
        'tema': tema
    })

@login_required
@require_POST
def salvar_foto(request):
    antiga = request.user.foto.name or None    # guardar antes de o form alterar o usuário
    form = FotoPerfilForm(request.POST, request.FILES, instance=request.user)

    if not request.FILES.get('foto') or not form.is_valid():
        erros = form.errors.get('foto')
        return JsonResponse(
            {'erro': erros[0] if erros else 'Escolha uma imagem.'},
            status=400
        )

    usuario = form.save()

    # Apaga a foto anterior do disco
    if antiga and antiga != usuario.foto.name:
        usuario.foto.storage.delete(antiga)

    return JsonResponse({'sucesso': True, 'url': usuario.foto.url})