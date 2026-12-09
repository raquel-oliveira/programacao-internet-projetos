from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import ProtectedError
from .models import Tarefa, Cliente, Categoria
from .forms import TarefaForm, ClienteForm, CategoriaForm

@login_required
def lista_tarefas(request):
    tarefas = Tarefa.objects.filter(usuario=request.user)
    categorias = Categoria.objects.filter(usuario=request.user)

    pesquisa = request.GET.get('pesquisa', '')
    prioridade = request.GET.get('prioridade', '')
    status = request.GET.get('status', '')
    categoria = request.GET.get('categoria', '')

    if pesquisa:
        tarefas = tarefas.filter(titulo__icontains=pesquisa)

    if prioridade in ['B', 'M', 'A']:
        tarefas = tarefas.filter(prioridade=prioridade)

    if status in ['P', 'E', 'C']:
        tarefas = tarefas.filter(status=status)

    if categoria.isdigit():
        tarefas = tarefas.filter(categoria_id=categoria)

    return render(request, 'tarefas/lista_tarefas.html', {
        'tarefas': tarefas,
        'categorias': categorias,
        'pesquisa': pesquisa,
        'prioridade': prioridade,
        'status': status,
        'categoria_selecionada': categoria
    })



@login_required
def nova_tarefa(request):
    if request.method == 'POST':
        formulario = TarefaForm(request.POST, usuario=request.user)

        if formulario.is_valid():
            tarefa = formulario.save(commit=False)
            tarefa.usuario = request.user
            tarefa.save()
            return redirect('lista_tarefas')
    else:
        formulario = TarefaForm(usuario=request.user)

    return render(request, 'tarefas/nova_tarefa.html', {
        'formulario': formulario
    })

@login_required
def editar_tarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id, usuario=request.user)

    if request.method == 'POST':
        formulario = TarefaForm(request.POST, instance=tarefa, usuario=request.user)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_tarefas')
    else:
        formulario = TarefaForm(instance=tarefa, usuario=request.user)

    return render(request, 'tarefas/editar_tarefa.html', {
        'formulario': formulario
    })
@login_required
def excluir_tarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id, usuario=request.user)

    if request.method == 'POST':
        tarefa.delete()
        return redirect('lista_tarefas')

    return render(request, 'tarefas/excluir_tarefa.html', {
        'tarefa': tarefa
    })
@login_required
def lista_clientes(request):
    clientes = Cliente.objects.filter(usuario=request.user).order_by('nome')

    return render(request, 'tarefas/lista_clientes.html', {
        'clientes': clientes
    })


@login_required
def novo_cliente(request):
    if request.method == 'POST':
        formulario = ClienteForm(request.POST)

        if formulario.is_valid():
            cliente = formulario.save(commit=False)
            cliente.usuario = request.user
            cliente.save()
            return redirect('lista_clientes')
    else:
        formulario = ClienteForm()

    return render(request, 'tarefas/novo_cliente.html', {
        'formulario': formulario
    })

@login_required
def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id, usuario=request.user)
    if request.method == 'POST':
        formulario = ClienteForm(request.POST, instance=cliente)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_clientes')
    else:
        formulario = ClienteForm(instance=cliente)

    return render(request, 'tarefas/editar_cliente.html', {
        'formulario': formulario
    })
@login_required
def excluir_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id, usuario=request.user)
    erro = None

    if request.method == 'POST':
        try:
            cliente.delete()
            return redirect('lista_clientes')
        except ProtectedError:
            erro = 'Este cliente possui tarefas associadas e não pode ser excluído.'

    return render(request, 'tarefas/excluir_cliente.html', {
        'cliente': cliente,
        'erro': erro
    })
@login_required
def lista_categorias(request):
    categorias = Categoria.objects.filter(usuario=request.user).order_by('nome')

    return render(request, 'tarefas/lista_categorias.html', {
        'categorias': categorias
    })


@login_required
def nova_categoria(request):
    if request.method == 'POST':
        formulario = CategoriaForm(request.POST, usuario=request.user)

        if formulario.is_valid():
            categoria = formulario.save(commit=False)
            categoria.usuario = request.user
            categoria.save()
            return redirect('lista_categorias')
    else:
        formulario = CategoriaForm(usuario=request.user)

    return render(request, 'tarefas/nova_categoria.html', {
        'formulario': formulario
    })

@login_required
def editar_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id, usuario=request.user)

    if request.method == 'POST':
        formulario = CategoriaForm(request.POST, instance=categoria, usuario=request.user)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_categorias')
    else:
        formulario = CategoriaForm(instance=categoria, usuario=request.user)

    return render(request, 'tarefas/editar_categoria.html', {
        'formulario': formulario
    })

@login_required
def excluir_categoria(request, id):
    categoria = get_object_or_404(Categoria, id=id, usuario=request.user)
    erro = None

    if request.method == 'POST':
        try:
            categoria.delete()
            return redirect('lista_categorias')
        except ProtectedError:
            erro = 'Esta categoria possui tarefas associadas e não pode ser excluída.'

    return render(request, 'tarefas/excluir_categoria.html', {
        'categoria': categoria,
        'erro': erro
    })
    
def cadastro(request):
    if request.method == 'POST':
        formulario = UserCreationForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('login')
    else:
        formulario = UserCreationForm()

    return render(request, 'registration/cadastro.html', {
        'formulario': formulario
    })


