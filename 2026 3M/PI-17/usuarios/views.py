
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import get_user_model, login, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.views.decorators.http import require_POST

from .forms import CadastroForms
from .models import Categoria, Tarefa, SessaoEstudo

User = get_user_model()


def index(request):
    return redirect("login")


def usuarios(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        senha = request.POST.get("senha", "")

        usuario = authenticate(
            request,
            username=email,
            password=senha
        )

        if usuario is not None:
            login(request, usuario)
            return redirect("painel")

        messages.error(request, "E-mail ou senha incorretos.")

    return render(request, "usuarios/usuarios.html")


def cadastro(request):
    if request.method == "POST":
        form = CadastroForms(request.POST)

        if form.is_valid():
            nome = form.cleaned_data["nome"]
            email = form.cleaned_data["email"].strip().lower()
            senha = form.cleaned_data["senha"]

            if User.objects.filter(username=email).exists():
                form.add_error("email", "Este e-mail já está cadastrado.")
            else:
                User.objects.create_user(
                    username=email,
                    email=email,
                    password=senha,
                    first_name=nome
                )
                messages.success(
                    request,
                    "Conta criada com sucesso! Faça login para continuar."
                )
                return redirect("login")
    else:
        form = CadastroForms()

    return render(request, "usuarios/cadastro.html", {"form": form})


@login_required(login_url="login")
def painel(request):
    usuario = request.user

    categorias = Categoria.objects.filter(usuario=usuario)
    tarefas = Tarefa.objects.filter(categoria__usuario=usuario).select_related(
        "categoria"
    )

    total_tarefas = tarefas.count()
    concluidas = tarefas.filter(status="C").count()
    pendentes = tarefas.filter(status="P").count()
    andamento = tarefas.filter(status="EA").count()

    tempo_total = SessaoEstudo.objects.filter(
        usuario=usuario
    ).aggregate(total=Sum("duracao_segundos"))["total"] or 0

    contexto = {
        "categorias": categorias,
        "tarefas": tarefas,
        "total_categorias": categorias.count(),
        "total_tarefas": total_tarefas,
        "concluidas": concluidas,
        "pendentes": pendentes,
        "andamento": andamento,
        "tempo_total": tempo_total,
        "sessoes": SessaoEstudo.objects.filter(
            usuario=usuario
        ).select_related("categoria")[:10],
    }

    return render(request, "painel/painel.html", contexto)


@login_required(login_url="login")
@require_POST
def materia_adicionar(request):
    nome = request.POST.get("nome", "").strip()
    descricao = request.POST.get("descricao", "").strip()

    if nome:
        if Categoria.objects.filter(usuario=request.user, nome__iexact=nome).exists():
            messages.error(request, "Você já possui uma matéria com esse nome.")
        else:
            Categoria.objects.create(
                usuario=request.user,
                nome=nome,
                descricao=descricao
            )
            messages.success(request, "Matéria adicionada com sucesso!")
    else:
        messages.error(request, "Informe o nome da matéria.")

    return redirect("painel")


@login_required(login_url="login")
@require_POST
def materia_editar(request, pk):
    materia = get_object_or_404(
        Categoria,
        pk=pk,
        usuario=request.user
    )

    nome = request.POST.get("nome", "").strip()
    descricao = request.POST.get("descricao", "").strip()

    if nome:
        materia.nome = nome
        materia.descricao = descricao
        materia.save()
        messages.success(request, "Matéria atualizada!")
    else:
        messages.error(request, "O nome da matéria não pode ficar vazio.")

    return redirect("painel")


@login_required(login_url="login")
@require_POST
def materia_excluir(request, pk):
    materia = get_object_or_404(
        Categoria,
        pk=pk,
        usuario=request.user
    )

    if materia.tarefas.exists():
        messages.error(
            request,
            "Não é possível excluir uma matéria que possui atividades."
        )
    else:
        materia.delete()
        messages.success(request, "Matéria excluída!")

    return redirect("painel")


@login_required(login_url="login")
@require_POST
def tarefa_adicionar(request):
    titulo = request.POST.get("titulo", "").strip()
    descricao = request.POST.get("descricao", "").strip()
    prazo = request.POST.get("prazo") or None
    prioridade = request.POST.get("prioridade", "M")
    status = request.POST.get("status", "P")
    categoria_id = request.POST.get("categoria")

    materia = get_object_or_404(
        Categoria,
        pk=categoria_id,
        usuario=request.user
    )

    if not titulo:
        messages.error(request, "Informe o título da atividade.")
    elif prioridade not in ["B", "M", "A"] or status not in ["P", "EA", "C"]:
        messages.error(request, "Prioridade ou status inválido.")
    else:
        Tarefa.objects.create(
            titulo=titulo,
            descricao=descricao,
            prazo=prazo,
            prioridade=prioridade,
            status=status,
            categoria=materia
        )
        messages.success(request, "Atividade adicionada!")

    return redirect("painel")


@login_required(login_url="login")
@require_POST
def tarefa_editar(request, pk):
    tarefa = get_object_or_404(
        Tarefa,
        pk=pk,
        categoria__usuario=request.user
    )

    titulo = request.POST.get("titulo", "").strip()
    categoria_id = request.POST.get("categoria")

    if not titulo:
        messages.error(request, "Informe o título da atividade.")
        return redirect("painel")

    materia = get_object_or_404(
        Categoria,
        pk=categoria_id,
        usuario=request.user
    )

    prioridade = request.POST.get("prioridade", "M")
    status = request.POST.get("status", "P")

    if prioridade not in ["B", "M", "A"] or status not in ["P", "EA", "C"]:
        messages.error(request, "Prioridade ou status inválido.")
        return redirect("painel")

    tarefa.titulo = titulo
    tarefa.descricao = request.POST.get("descricao", "").strip()
    tarefa.prazo = request.POST.get("prazo") or None
    tarefa.prioridade = prioridade
    tarefa.status = status
    tarefa.categoria = materia
    tarefa.save()

    messages.success(request, "Atividade atualizada!")
    return redirect("painel")


@login_required(login_url="login")
@require_POST
def tarefa_excluir(request, pk):
    tarefa = get_object_or_404(
        Tarefa,
        pk=pk,
        categoria__usuario=request.user
    )
    tarefa.delete()
    messages.success(request, "Atividade excluída!")
    return redirect("painel")


@login_required(login_url="login")
@require_POST
def sessao_adicionar(request):
    try:
        duracao = int(request.POST.get("duracao_segundos", "0"))
    except (TypeError, ValueError):
        duracao = 0

    categoria_id = request.POST.get("categoria") or None

    if duracao <= 0:
        messages.error(request, "A duração da sessão é inválida.")
        return redirect("painel")

    if duracao > 86400:
        messages.error(request, "A sessão informada ultrapassa 24 horas.")
        return redirect("painel")

    materia = None
    if categoria_id:
        materia = get_object_or_404(
            Categoria,
            pk=categoria_id,
            usuario=request.user
        )

    SessaoEstudo.objects.create(
        usuario=request.user,
        categoria=materia,
        duracao_segundos=duracao
    )

    messages.success(request, "Sessão de estudo salva!")
    return redirect("painel")
