from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CategoriaForm, TarefaForm
from .models import Categoria, Tarefa

# Ciclo do botao de status: Pendente -> Em andamento -> Concluida -> Pendente
PROXIMO_STATUS = {"P": "EA", "EA": "C", "C": "P"}


@login_required
def lista_tarefas(request):
    tarefas = (
        Tarefa.objects.filter(usuario=request.user)
        .select_related("categoria")
    )
    contadores = {
        "total": tarefas.count(),
        "pendentes": tarefas.filter(status="P").count(),
        "andamento": tarefas.filter(status="EA").count(),
        "concluidas": tarefas.filter(status="C").count(),
    }
    return render(request, "tarefas/lista_tarefas.html", {
        "tarefas": tarefas,
        "contadores": contadores,
    })


@login_required
def form_tarefa(request):
    if request.method == "POST":
        form = TarefaForm(request.POST)
        if form.is_valid():
            tarefa = form.save(commit=False)
            tarefa.usuario = request.user
            tarefa.save()
            messages.success(request, "Tarefa criada com sucesso!")
            return redirect("lista_tarefas")
    else:
        form = TarefaForm()
    return render(request, "tarefas/criar_tarefa.html", {"form": form})


@login_required
def editar_tarefa(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk, usuario=request.user)
    if request.method == "POST":
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            messages.success(request, "Tarefa atualizada com sucesso!")
            return redirect("lista_tarefas")
    else:
        form = TarefaForm(instance=tarefa)
    return render(request, "tarefas/criar_tarefa.html", {"form": form, "tarefa": tarefa})


@login_required
@require_POST
def excluir_tarefa(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk, usuario=request.user)
    tarefa.delete()
    messages.success(request, "Tarefa excluída.")
    return redirect("lista_tarefas")


@login_required
@require_POST
def alterar_status(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk, usuario=request.user)
    tarefa.status = PROXIMO_STATUS.get(tarefa.status, "P")
    tarefa.save(update_fields=["status"])
    return redirect("lista_tarefas")


@login_required
def categorias(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoria criada com sucesso!")
            return redirect("categorias")
    else:
        form = CategoriaForm()
    return render(request, "tarefas/categorias.html", {
        "form": form,
        "categorias": Categoria.objects.all(),
    })


@login_required
@require_POST
def excluir_categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    try:
        categoria.delete()
        messages.success(request, "Categoria excluída.")
    except ProtectedError:
        messages.error(
            request,
            "Não é possível excluir: existem tarefas usando esta categoria.",
        )
    return redirect("categorias")
