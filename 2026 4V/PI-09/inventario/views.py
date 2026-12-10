import io
import uuid
from datetime import datetime, date
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.db.models import Sum
from django.utils import timezone
import openpyxl
from openpyxl.styles import Font, PatternFill
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from .models import Material, Movimentacao, Emprestimo


@login_required(login_url='login')
def dashboard_view(request):
    materiais = Material.objects.all()
    total_materiais = materiais.count()
    total_entradas = Movimentacao.objects.filter(tipo='entrada').count()
    total_retiradas = Movimentacao.objects.filter(tipo='retirada').count()
    materiais_criticos = [m for m in materiais if m.quantidade <= m.estoque_minimo]
    ultimas_movimentacoes = Movimentacao.objects.select_related('material', 'usuario')[:5]

    return render(request, 'inventario/dashboard.html', {
        'total_materiais': total_materiais,
        'total_entradas': total_entradas,
        'total_retiradas': total_retiradas,
        'total_criticos': len(materiais_criticos),
        'materiais_criticos': materiais_criticos,
        'ultimas_movimentacoes': ultimas_movimentacoes,
    })


@login_required(login_url='login')
def estoque_view(request):
    materiais = Material.objects.all()
    nome = request.GET.get('nome', '').strip()
    codigo = request.GET.get('codigo', '').strip()
    categoria = request.GET.get('categoria', '').strip()

    if nome:
        materiais = materiais.filter(nome__icontains=nome)
    if codigo:
        materiais = materiais.filter(codigo__icontains=codigo)
    if categoria:
        materiais = materiais.filter(categoria=categoria)

    categorias = (
        Material.objects.exclude(categoria='')
        .values_list('categoria', flat=True)
        .distinct()
        .order_by('categoria')
    )

    return render(request, 'inventario/estoque.html', {
        'materiais': materiais,
        'categorias': categorias,
    })


@login_required(login_url='login')
def cadastro_material_view(request):
    if request.method == 'POST':
        nome = request.POST.get('nome', '').strip()
        codigo = request.POST.get('codigo', '').strip() or f"MAT-{uuid.uuid4().hex[:6].upper()}"
        categoria = request.POST.get('categoria', '').strip()
        quantidade = int(request.POST.get('quantidade') or 0)
        estoque_minimo = int(request.POST.get('estoque_minimo') or 0)
        localizacao = request.POST.get('localizacao', '').strip()
        tipo = request.POST.get('tipo', '').strip() or ('permanente' if request.POST.get('permanente') == 'on' else 'consumivel')

        if Material.objects.filter(codigo=codigo).exists():
            messages.error(request, f'Já existe um material cadastrado com o código "{codigo}".')
            return redirect('cadastro_material')

        material = Material.objects.create(
            nome=nome,
            codigo=codigo,
            categoria=categoria,
            quantidade=quantidade,
            estoque_minimo=estoque_minimo,
            localizacao=localizacao,
            tipo=tipo,
        )

        if quantidade > 0:
            Movimentacao.objects.create(
                material=material,
                tipo='entrada',
                quantidade=quantidade,
                data=timezone.localdate(),
                usuario=request.user,
                observacao='Cadastro inicial do material',
            )

        messages.success(request, f'Material "{nome}" cadastrado com sucesso!')
        return redirect('cadastro_material')

    return render(request, 'inventario/cadastro_material.html')


@login_required(login_url='login')
def entrada_material_view(request):
    if request.method == 'POST':
        material_id = request.POST.get('material')
        quantidade = int(request.POST.get('quantidade') or 0)
        data_entrada = request.POST.get('data_entrada') or timezone.localdate()
        observacao = request.POST.get('observacao', '').strip()

        material = get_object_or_404(Material, id=material_id)
        if quantidade <= 0:
            messages.error(request, 'A quantidade deve ser maior que zero.')
        else:
            material.quantidade += quantidade
            material.save()

            Movimentacao.objects.create(
                material=material,
                tipo='entrada',
                quantidade=quantidade,
                data=data_entrada,
                usuario=request.user,
                observacao=observacao,
            )
            messages.success(request, f'Entrada de {quantidade} unidade(s) de "{material.nome}" registrada!')
            return redirect('entrada_material')

    materiais = Material.objects.all().order_by('nome')
    return render(request, 'inventario/entrada_material.html', {'materiais': materiais})


@login_required(login_url='login')
def retirada_material_view(request):
    if request.method == 'POST':
        material_id = request.POST.get('material')
        quantidade = int(request.POST.get('quantidade') or 0)
        requisitante = request.POST.get('requisitante', '').strip()
        matricula = request.POST.get('matricula', '').strip()
        setor = request.POST.get('setor', '').strip()
        data_retirada = request.POST.get('data_retirada') or timezone.localdate()
        observacao = request.POST.get('observacao', '').strip()

        material = get_object_or_404(Material, id=material_id)
        if quantidade <= 0:
            messages.error(request, 'A quantidade deve ser maior que zero.')
        elif quantidade > material.quantidade:
            messages.error(request, f'Estoque insuficiente. Disponível: {material.quantidade}.')
        else:
            material.quantidade -= quantidade
            material.save()

            Movimentacao.objects.create(
                material=material,
                tipo='retirada',
                quantidade=quantidade,
                data=data_retirada,
                usuario=request.user,
                requisitante=requisitante,
                matricula=matricula,
                setor=setor,
                observacao=observacao,
            )
            messages.success(request, f'Retirada de {quantidade} unidade(s) de "{material.nome}" registrada!')
            return redirect('retirada_material')

    materiais = Material.objects.all().order_by('nome')
    return render(request, 'inventario/retirada_material.html', {'materiais': materiais})


@login_required(login_url='login')
def emprestimo_view(request):
    if request.method == 'POST':
        material_id = request.POST.get('material')
        quantidade = int(request.POST.get('quantidade') or 1)
        usuario_nome = (request.POST.get('usuario_nome') or request.POST.get('requisitante') or '').strip()
        matricula = request.POST.get('matricula', '').strip()
        setor = request.POST.get('setor', '').strip()
        data_emprestimo = request.POST.get('data_emprestimo') or timezone.localdate()
        data_prevista = request.POST.get('data_prevista') or timezone.localdate()

        material = get_object_or_404(Material, id=material_id)
        if quantidade <= 0:
            messages.error(request, 'A quantidade deve ser maior que zero.')
        elif quantidade > material.quantidade:
            messages.error(request, f'Estoque insuficiente. Disponível: {material.quantidade}.')
        else:
            material.quantidade -= quantidade
            material.save()

            Emprestimo.objects.create(
                material=material,
                usuario_nome=usuario_nome,
                matricula=matricula,
                data_emprestimo=data_emprestimo,
                data_prevista=data_prevista,
                devolvido=False,
                registrado_por=request.user,
            )

            Movimentacao.objects.create(
                material=material,
                tipo='emprestimo',
                quantidade=quantidade,
                data=data_emprestimo,
                usuario=request.user,
                requisitante=usuario_nome,
                matricula=matricula,
                setor=setor,
                observacao=f'Devolução prevista para {data_prevista}',
            )
            messages.success(request, f'Empréstimo de "{material.nome}" registrado com sucesso!')
            return redirect('emprestimo')

    materiais = Material.objects.all().order_by('nome')
    emprestimos_ativos = Emprestimo.objects.filter(devolvido=False).select_related('material')
    return render(request, 'inventario/emprestimo.html', {
        'materiais': materiais,
        'emprestimos': emprestimos_ativos,
    })


@login_required(login_url='login')
def devolucao_view(request):
    if request.method == 'POST':
        emprestimo_id = request.POST.get('emprestimo_id')
        emprestimo = get_object_or_404(Emprestimo, id=emprestimo_id, devolvido=False)

        hoje = timezone.localdate()
        emprestimo.devolvido = True
        emprestimo.data_devolucao = hoje
        emprestimo.save()

        material = emprestimo.material
        material.quantidade += 1
        material.save()

        Movimentacao.objects.create(
            material=material,
            tipo='devolucao',
            quantidade=1,
            data=hoje,
            usuario=request.user,
            requisitante=emprestimo.usuario_nome,
            matricula=emprestimo.matricula,
            observacao=f'Devolução de empréstimo #{emprestimo.id}',
        )
        messages.success(request, f'Devolução de "{material.nome}" concluída!')
        return redirect('devolucao')

    emprestimos_ativos = Emprestimo.objects.filter(devolvido=False).select_related('material')
    return render(request, 'inventario/devolucao.html', {'emprestimos': emprestimos_ativos})


@login_required(login_url='login')
def historico_view(request):
    movimentacoes = Movimentacao.objects.select_related('material', 'usuario').all()
    data_inicio = request.GET.get('data_inicio', '').strip()
    data_fim = request.GET.get('data_fim', '').strip()
    usuario = request.GET.get('usuario', '').strip()
    material = request.GET.get('material', '').strip()
    tipo = request.GET.get('tipo', '').strip()
    setor = request.GET.get('setor', '').strip()

    if data_inicio:
        movimentacoes = movimentacoes.filter(data__gte=data_inicio)
    if data_fim:
        movimentacoes = movimentacoes.filter(data__lte=data_fim)
    if usuario:
        movimentacoes = movimentacoes.filter(usuario__username__icontains=usuario)
    if material:
        movimentacoes = movimentacoes.filter(material__nome__icontains=material)
    if tipo:
        movimentacoes = movimentacoes.filter(tipo=tipo)
    if setor:
        movimentacoes = movimentacoes.filter(setor__icontains=setor)

    return render(request, 'inventario/historico.html', {'movimentacoes': movimentacoes})


def _montar_dados_relatorio(request):
    data_inicio = request.GET.get('data_inicio', '').strip()
    data_fim = request.GET.get('data_fim', '').strip()
    setor = request.GET.get('setor', '').strip()
    categoria = request.GET.get('categoria', '').strip()
    material_id = request.GET.get('material', '').strip()
    tipo_relatorio = request.GET.get('tipo_relatorio', '').strip()

    colunas = []
    resultados = []
    titulo = 'Relatório de Estoque'

    if not tipo_relatorio:
        return titulo, colunas, resultados

    movs = Movimentacao.objects.select_related('material', 'usuario').all()
    if data_inicio:
        movs = movs.filter(data__gte=data_inicio)
    if data_fim:
        movs = movs.filter(data__lte=data_fim)
    if setor:
        movs = movs.filter(setor__icontains=setor)
    if categoria:
        movs = movs.filter(material__categoria=categoria)
    if material_id:
        movs = movs.filter(material_id=material_id)

    if tipo_relatorio == 'consumo-periodo':
        titulo = 'Relatório de Consumo por Período'
        colunas = ['Material', 'Categoria', 'Total Retirado/Emprestado']
        dados = (
            movs.filter(tipo__in=['retirada', 'emprestimo'])
            .values('material__nome', 'material__categoria')
            .annotate(total=Sum('quantidade'))
            .order_by('-total')
        )
        resultados = [
            [item['material__nome'], item['material__categoria'] or '—', item['total']]
            for item in dados
        ]

    elif tipo_relatorio == 'consumo-setor':
        titulo = 'Relatório de Consumo por Setor'
        colunas = ['Setor', 'Material', 'Total Consumido']
        dados = (
            movs.filter(tipo__in=['retirada', 'emprestimo'])
            .values('setor', 'material__nome')
            .annotate(total=Sum('quantidade'))
            .order_by('setor', '-total')
        )
        resultados = [
            [item['setor'] or 'Não informado', item['material__nome'], item['total']]
            for item in dados
        ]

    elif tipo_relatorio == 'estoque-critico':
        titulo = 'Relatório de Estoque Crítico'
        colunas = ['Código', 'Material', 'Categoria', 'Disponível', 'Estoque Mínimo', 'Localização']
        materiais_qs = Material.objects.all()
        if categoria:
            materiais_qs = materiais_qs.filter(categoria=categoria)
        if material_id:
            materiais_qs = materiais_qs.filter(id=material_id)

        for m in materiais_qs:
            if m.quantidade <= m.estoque_minimo:
                resultados.append([
                    m.codigo,
                    m.nome,
                    m.categoria or '—',
                    m.quantidade,
                    m.estoque_minimo,
                    m.localizacao or '—',
                ])

    elif tipo_relatorio == 'movimentacoes':
        titulo = 'Relatório Geral de Movimentações'
        colunas = ['Data', 'Material', 'Tipo', 'Quantidade', 'Requisitante/Usuário', 'Setor']
        for m in movs:
            responsavel = m.requisitante or (m.usuario.username if m.usuario else '—')
            resultados.append([
                m.data.strftime('%d/%m/%Y'),
                m.material.nome,
                m.get_tipo_display(),
                m.quantidade,
                responsavel,
                m.setor or '—',
            ])

    return titulo, colunas, resultados


def _exportar_excel(titulo, colunas, resultados):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = 'Relatório'

    ws.append([titulo])
    ws['A1'].font = Font(bold=True, size=14)
    ws.append([])
    ws.append(colunas)

    header_fill = PatternFill(start_color='4B2E83', end_color='4B2E83', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF')
    for cell in ws[3]:
        cell.fill = header_fill
        cell.font = header_font

    for linha in resultados:
        ws.append(linha)

    for col in ws.columns:
        max_len = max(len(str(cell.value or '')) for cell in col)
        ws.column_dimensions[col[0].column_letter].width = max(max_len + 4, 14)

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename="relatorio_estoque.xlsx"'
    wb.save(response)
    return response


def _exportar_pdf(titulo, colunas, resultados):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=landscape(A4), rightMargin=24, leftMargin=24, topMargin=24, bottomMargin=24)
    styles = getSampleStyleSheet()
    elementos = [
        Paragraph(titulo, styles['Title']),
        Paragraph(f"Gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M')}", styles['Normal']),
        Spacer(1, 16),
    ]

    dados_tabela = [colunas] + [[str(valor) for valor in linha] for linha in resultados]
    tabela = Table(dados_tabela, repeatRows=1)
    tabela.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4B2E83')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F5F5F7')]),
        ('PADDING', (0, 0), (-1, -1), 6),
    ]))
    elementos.append(tabela)

    doc.build(elementos)
    buffer.seek(0)

    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="relatorio_estoque.pdf"'
    return response


@login_required(login_url='login')
def relatorios_view(request):
    titulo, colunas, resultados = _montar_dados_relatorio(request)
    exportar = request.GET.get('exportar', '').strip()

    if exportar == 'excel':
        if not resultados:
            messages.warning(request, 'Gere um relatório com resultados antes de exportar para Excel.')
        else:
            return _exportar_excel(titulo, colunas, resultados)

    if exportar == 'pdf':
        if not resultados:
            messages.warning(request, 'Gere um relatório com resultados antes de exportar para PDF.')
        else:
            return _exportar_pdf(titulo, colunas, resultados)

    categorias = (
        Material.objects.exclude(categoria='')
        .values_list('categoria', flat=True)
        .distinct()
        .order_by('categoria')
    )
    materiais = Material.objects.all().order_by('nome')

    return render(request, 'inventario/relatorios.html', {
        'categorias': categorias,
        'materiais': materiais,
        'colunas': colunas,
        'resultados': resultados,
    })