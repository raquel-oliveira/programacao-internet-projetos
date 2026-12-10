from django.contrib.auth.decorators import login_required
from django.db import models
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import AvaliacaoForm, QuestaoForm, RespostaForm
from .models import Avaliacao, Questao, Resposta


@login_required
def dashboard(request):
    agora = timezone.now()

    avaliacoes = Avaliacao.objects.filter(
        models.Q(professor=request.user)
        | models.Q(inicio__lte=agora, fim__gte=agora)
    ).distinct()

    return render(request, "tarefas/dashboard.html", {
        "avaliacoes": avaliacoes,
    })


@login_required
def listar_tarefa(request):
    # Qualquer usuário autenticado pode visualizar as avaliações.
    avaliacoes = Avaliacao.objects.all()

    return render(request, "tarefas/listar_tarefa.html", {
        "avaliacoes": avaliacoes,
    })


@login_required
def criar_tarefa(request):
    form = AvaliacaoForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        avaliacao = form.save(commit=False)
        avaliacao.professor = request.user
        avaliacao.save()

        return redirect(
            "tarefas:detalhar_avaliacao",
            pk=avaliacao.pk,
        )

    return render(request, "tarefas/criar_tarefa.html", {
        "form": form,
    })


@login_required
def detalhar_avaliacao(request, pk):
    avaliacao = get_object_or_404(Avaliacao, pk=pk)

    questoes = avaliacao.questoes.select_related(
        "avaliacao"
    ).prefetch_related("alternativas")

    respostas_usuario = Resposta.objects.filter(
        aluno=request.user,
        questao__avaliacao=avaliacao,
    ).select_related("questao", "alternativa")

    respostas = {
        resposta.questao_id: resposta
        for resposta in respostas_usuario
    }

    return render(request, "tarefas/detalhar_avaliacao.html", {
        "avaliacao": avaliacao,
        "questoes": questoes,
        "respostas": respostas,
    })


@login_required
def editar_avaliacao(request, pk):
    avaliacao = get_object_or_404(Avaliacao, pk=pk)

    if avaliacao.professor != request.user:
        return render(request, "403.html", status=403)

    form = AvaliacaoForm(
        request.POST or None,
        instance=avaliacao,
    )

    if request.method == "POST" and form.is_valid():
        form.save()

        return redirect(
            "tarefas:detalhar_avaliacao",
            pk=avaliacao.pk,
        )

    return render(request, "tarefas/criar_tarefa.html", {
        "form": form,
        "avaliacao": avaliacao,
    })


@login_required
@require_POST
def excluir_avaliacao(request, pk):
    avaliacao = get_object_or_404(Avaliacao, pk=pk)

    if avaliacao.professor != request.user:
        return render(request, "403.html", status=403)

    avaliacao.delete()

    return redirect("tarefas:listar_tarefas")


@login_required
def criar_questao(request, tarefa_pk):
    avaliacao = get_object_or_404(Avaliacao, pk=tarefa_pk)

    if avaliacao.professor != request.user:
        return render(request, "403.html", status=403)

    form = QuestaoForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        questao = form.save(commit=False)
        questao.avaliacao = avaliacao
        questao.save()

        return redirect(
            "tarefas:editar_questao",
            tarefa_pk=avaliacao.pk,
            pk=questao.pk,
        )

    return render(request, "tarefas/form_questao.html", {
        "form": form,
        "avaliacao": avaliacao,
    })


@login_required
def editar_questao(request, tarefa_pk, pk):
    avaliacao = get_object_or_404(Avaliacao, pk=tarefa_pk)

    if avaliacao.professor != request.user:
        return render(request, "403.html", status=403)

    questao = get_object_or_404(
        Questao,
        pk=pk,
        avaliacao=avaliacao,
    )

    form = QuestaoForm(
        request.POST or None,
        instance=questao,
    )

    if request.method == "POST" and form.is_valid():
        form.save()

        return redirect(
            "tarefas:detalhar_avaliacao",
            pk=avaliacao.pk,
        )

    return render(request, "tarefas/form_questao.html", {
        "form": form,
        "avaliacao": avaliacao,
        "questao": questao,
    })


@login_required
@require_POST
def excluir_questao(request, tarefa_pk, pk):
    avaliacao = get_object_or_404(Avaliacao, pk=tarefa_pk)

    if avaliacao.professor != request.user:
        return render(request, "403.html", status=403)

    questao = get_object_or_404(
        Questao,
        pk=pk,
        avaliacao=avaliacao,
    )

    questao.delete()

    return redirect(
        "tarefas:detalhar_avaliacao",
        pk=avaliacao.pk,
    )


@login_required
def responder_questao(request, tarefa_pk, questao_pk):
    avaliacao = get_object_or_404(Avaliacao, pk=tarefa_pk)

    questao = get_object_or_404(
        Questao,
        pk=questao_pk,
        avaliacao=avaliacao,
    )

    if not avaliacao.esta_aberta:
        return render(
            request,
            "tarefas/resposta_fechada.html",
            {"avaliacao": avaliacao},
            status=403,
        )

    resposta = Resposta.objects.filter(
        aluno=request.user,
        questao=questao,
    ).first()

    form = RespostaForm(
        request.POST or None,
        instance=resposta,
        questao=questao,
        aluno=request.user,
    )

    if request.method == "POST" and form.is_valid():
        form.save()

        return redirect(
            "tarefas:detalhar_avaliacao",
            pk=avaliacao.pk,
        )

    return render(request, "tarefas/form_resposta.html", {
        "avaliacao": avaliacao,
        "questao": questao,
        "form": form,
        "resposta": resposta,
    })