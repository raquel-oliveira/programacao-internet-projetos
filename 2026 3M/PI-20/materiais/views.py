from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import ProtectedError
from .models import Material

@login_required
def listar_materiais(request):
    materiais = Material.objects.all().order_by('nome')
    return render(request, 'materiais/listar.html', {'materiais': materiais})

@login_required
def cadastrar_material(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')
        quantidade = int(request.POST.get('quantidade') or 0)
        estoque_minimo = int(request.POST.get('estoque_minimo') or 5)

        Material.objects.create(
            nome=nome,
            descricao=descricao,
            quantidade=quantidade,
            estoque_minimo=estoque_minimo
        )
        messages.success(request, 'Material cadastrado com sucesso!')
        return redirect('listar_materiais')

    return render(request, 'materiais/form.html', {'titulo': 'Cadastrar Material'})

@login_required
def editar_material(request, id):
    material = get_object_or_404(Material, id=id)
    if request.method == 'POST':
        material.nome = request.POST.get('nome')
        material.descricao = request.POST.get('descricao')
        material.quantidade = int(request.POST.get('quantidade') or 0)
        material.estoque_minimo = int(request.POST.get('estoque_minimo') or 5)
        material.save()
        messages.success(request, 'Material atualizado com sucesso!')
        return redirect('listar_materiais')

    return render(request, 'materiais/form.html', {'titulo': 'Editar Material', 'material': material})

@login_required
def excluir_material(request, id):
    material = get_object_or_404(Material, id=id)
    if request.method == 'POST':
        try:
            material.delete()
            messages.success(request, 'Material excluído com sucesso!')
        except ProtectedError:
            messages.error(request, 'Não é possível excluir este material pois já existem movimentações vinculadas a ele.')
    return redirect('listar_materiais')