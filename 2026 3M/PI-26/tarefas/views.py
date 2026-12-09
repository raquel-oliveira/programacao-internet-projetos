from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Evento, Cadeira
from .forms import EventoForm
from django.contrib.auth.hashers import check_password

# --- CRUD DE EVENTOS ---

@login_required
def lista_eventos(request):
    eventos = Evento.objects.all().order_by('data', 'horario')
    return render(request, 'eventos.html', {'eventos': eventos})

@login_required
def criar_evento(request):
    if request.method == 'POST':
        form = EventoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento cadastrado com sucesso!')
            return redirect('lista_eventos')
        else:
            messages.error(request, 'Verifique os erros no formulário abaixo.')
    else:
        form = EventoForm()
    return render(request, 'form_evento.html', {'form': form, 'acao': 'Cadastrar'})

@login_required
def editar_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        form = EventoForm(request.POST, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento atualizado com sucesso!')
            return redirect('lista_eventos')
        else:
            messages.error(request, 'Erro ao atualizar o evento.')
    else:
        form = EventoForm(instance=evento)
    return render(request, 'form_evento.html', {'form': form, 'acao': 'Editar'})

@login_required
def excluir_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    if request.method == 'POST':
        evento.delete()
        messages.warning(request, 'Evento excluído com sucesso.')
        return redirect('lista_eventos')
    return render(request, 'confirmar_exclusao.html', {'evento': evento})

# --- MAPA E RESERVA DE CADEIRAS ---

@login_required
def mapa_cadeiras(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    cadeiras = evento.cadeiras.all().order_by('id')
    minhas_cadeiras = cadeiras.filter(usuario=request.user)
    return render(request, 'mapa_cadeiras.html', {
        'evento': evento,
        'cadeiras': cadeiras,
        'minhas_cadeiras': minhas_cadeiras
    })

@login_required
def reservar_cadeira(request, cadeira_id):
    cadeira = get_object_or_404(Cadeira, id=cadeira_id)
    if not cadeira.reservada:
        cadeira.reservada = True
        cadeira.usuario = request.user
        cadeira.save()
        messages.success(request, f'Cadeira {cadeira.codigo} reservada com sucesso!')
    else:
        messages.error(request, 'Essa cadeira já está ocupada.')
    return redirect('mapa_cadeiras', evento_id=cadeira.evento.id)

@login_required
def cancelar_reserva(request, cadeira_id):
    cadeira = get_object_or_404(Cadeira, id=cadeira_id)
    if cadeira.usuario == request.user:
        cadeira.reservada = False
        cadeira.usuario = None
        cadeira.save()
        messages.warning(request, f'Reserva da cadeira {cadeira.codigo} cancelada.')
    else:
        messages.error(request, 'Você não tem permissão para cancelar esta reserva.')
    return redirect('mapa_cadeiras', evento_id=cadeira.evento.id)

# --- AUTENTICAÇÃO ---

def cadastro_usuario(request):
    if request.method == 'POST':
        nome = request.POST.get('nome', '').strip()
        matricula = request.POST.get('matricula', '').strip()
        email = request.POST.get('email', '').strip()
        senha = request.POST.get('senha', '').strip()
        
        # Verifica se algum usuário já cadastrado utiliza essa mesma senha
        for usuario_existente in User.objects.all():
            if check_password(senha, usuario_existente.password):
                messages.error(request, 'Esta senha já está em uso por outra conta. Por favor, escolha uma senha diferente.')
                return render(request, 'cadastro.html')

        if len(senha) < 6:
            messages.error(request, 'A senha deve ter pelo menos 6 caracteres.')
        if not nome or not matricula or not email or not senha:
            messages.error(request, 'Preencha todos os campos obrigatórios (Nome, Matrícula e Senha).')
            return redirect('cadastro')

        if User.objects.filter(username=matricula).exists():
            messages.error(request, 'Esta matrícula do SUAP já está cadastrada.')
            return redirect('cadastro')

        user = User.objects.create_user(
            username=matricula,
            email=email,
            password=senha,
            first_name=nome
        )
        login(request, user)
        messages.success(request, 'Cadastro realizado com sucesso!')
        return redirect('lista_eventos')

    return render(request, 'cadastro.html')

def login_usuario(request):
    if request.method == 'POST':
        matricula = request.POST.get('matricula', '').strip()
        senha = request.POST.get('senha', '').strip()
        user = authenticate(request, username=matricula, password=senha)
        if user is not None:
            login(request, user)
            return redirect('lista_eventos')
        else:

            messages.error(request, 'Matrícula ou senha inválidos.')

            messages.error(request, 'Matrícula ou senha inválidos. Verifique seus dados e tente novamente!')
            return redirect('login')

    return render(request, 'login.html')

def logout_usuario(request):
    logout(request)
    messages.info(request, 'Você saiu do sistema.')
    return redirect('login')