from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from .models import Movimentacao
from materiais.models import Material

@login_required
def listar_movimentacoes(request):
    movimentacoes = Movimentacao.objects.select_related('material', 'usuario').order_by('-data_movimentacao')
    return render(request, 'movimentacoes/listar.html', {'movimentacoes': movimentacoes})

@login_required
def registrar_movimentacao(request):
    materiais = Material.objects.all().order_by('nome')

    if request.method == 'POST':
        material_id = request.POST.get('material')
        tipo = request.POST.get('tipo')
        quantidade = int(request.POST.get('quantidade') or 0)
        observacao = request.POST.get('observacao')

        material = get_object_or_404(Material, id=material_id)

        if quantidade <= 0:
            messages.error(request, 'A quantidade deve ser maior que zero.')
            return render(request, 'movimentacoes/form.html', {'materiais': materiais})

        if tipo == 'S' and material.quantidade < quantidade:
            messages.error(request, f'Estoque insuficiente! Disponível: {material.quantidade} unidade(s).')
            return render(request, 'movimentacoes/form.html', {'materiais': materiais})

        with transaction.atomic():
            Movimentacao.objects.create(
                material=material,
                usuario=request.user,
                tipo=tipo,
                quantidade=quantidade,
                observacao=observacao
            )

            if tipo == 'E':
                material.quantidade += quantidade
            elif tipo == 'S':
                material.quantidade -= quantidade
            material.save()

        messages.success(request, 'Movimentação registrada e estoque atualizado com sucesso!')
        return redirect('listar_movimentacoes')

    return render(request, 'movimentacoes/form.html', {'materiais': materiais})