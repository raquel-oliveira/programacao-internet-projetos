from decimal import Decimal, InvalidOperation
from functools import wraps
from uuid import UUID

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Q
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_POST, require_http_methods

from .forms import TransacaoForm, MetaForm, LimiteForm, CategoriaFinanceiraForm
from .models import (Alerta, CategoriaFinanceira, Transacao, LimiteCategoria,
                     MetaFinanceira, VinculoResponsavel)
from .servicos import conta_ativa, eh_menor, verificar_alertas, enviar_convite_responsavel

DEFAULTS=[('Mesada','R','💵'),('Salário','R','💼'),('Presente','R','🎁'),('Outros ganhos','R','✨'),('Alimentação','D','🍔'),('Transporte','D','🚌'),('Lazer','D','🎮'),('Compras','D','🛍️'),('Educação','D','📚'),('Saúde','D','🩺'),('Contas','D','🏠'),('Outros gastos','D','📦')]
MESES = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']


def categorias_usuario(user):
    for nome, tipo, icone in DEFAULTS:
        CategoriaFinanceira.objects.get_or_create(usuario=None, nome=nome, defaults={'tipo': tipo, 'icone': icone})
    return CategoriaFinanceira.objects.filter(usuario=user) | CategoriaFinanceira.objects.filter(usuario__isnull=True)


def brl(value):
    return f'R$ {value:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def conta_ativa_required(view):
    """RN02: menores de idade so usam a conta depois que o responsavel confirma o vinculo."""
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not conta_ativa(request.user):
            messages.warning(request, 'Sua conta será liberada quando um responsável confirmar o vínculo. '
                                      'Gere o convite abaixo e compartilhe o código com ele.')
            return redirect('parental')
        return view(request, *args, **kwargs)
    return wrapper


def avisar_alertas(request, novos):
    """Mostra na hora (nudge) os alertas que acabaram de ser gerados."""
    for a in novos:
        if a.nivel == 'L':
            messages.warning(request, f'Limite de {a.categoria.nome} atingido: {a.percentual}% do valor definido para o mês.')
        else:
            messages.warning(request, f'Atenção: você já usou {a.percentual}% do limite de {a.categoria.nome} neste mês.')


@login_required
@conta_ativa_required
def dashboard(request):
    categorias_usuario(request.user)
    qs = Transacao.objects.filter(usuario=request.user)
    receitas = qs.filter(tipo='R').aggregate(v=Sum('valor'))['v'] or Decimal('0')
    despesas = qs.filter(tipo='D').aggregate(v=Sum('valor'))['v'] or Decimal('0')
    mes = timezone.localdate().month
    ano = timezone.localdate().year
    deste_mes = qs.filter(data__month=mes, data__year=ano)
    gastos_mes = deste_mes.filter(tipo='D').aggregate(v=Sum('valor'))['v'] or Decimal('0')
    limites = LimiteCategoria.objects.filter(usuario=request.user)
    limite_info = []
    for l in limites:
        gastos = deste_mes.filter(tipo='D', categoria=l.categoria).aggregate(v=Sum('valor'))['v'] or Decimal('0')
        pct = int(gastos / l.valor * 100) if l.valor else 0
        if pct >= 80:
            limite_info.append({'categoria': l.categoria.nome, 'valor': l.valor, 'gastos': gastos, 'pct': pct,
                                'nivel': 'danger' if pct >= 100 else 'warning'})
    metas = MetaFinanceira.objects.filter(usuario=request.user)
    # evolucao mensal de receitas e despesas no ano (grafico de linha)
    por_mes = {x['data__month']: x for x in qs.filter(data__year=ano).values('data__month').annotate(
        receita=Sum('valor', filter=Q(tipo='R')), despesa=Sum('valor', filter=Q(tipo='D')))}
    evolucao = {
        'labels': MESES,
        'receitas': [float(por_mes.get(m, {}).get('receita') or 0) for m in range(1, 13)],
        'despesas': [float(por_mes.get(m, {}).get('despesa') or 0) for m in range(1, 13)],
    }
    return render(request, 'financeira/dashboard.html', {
        'receitas': receitas, 'despesas': despesas, 'saldo': receitas - despesas, 'gastos_mes': gastos_mes,
        'transacoes': qs[:6], 'metas': metas[:3], 'alertas': limite_info, 'ano': ano,
        'cats': list(deste_mes.filter(tipo='D').values('categoria__nome').annotate(total=Sum('valor'))),
        'evolucao': evolucao, 'tem_evolucao': bool(por_mes)})


@login_required
@conta_ativa_required
def transacoes(request):
    categorias_usuario(request.user)
    qs = Transacao.objects.filter(usuario=request.user)
    tipo = request.GET.get('tipo')
    if_tipo = tipo if tipo in ('R', 'D') else None
    if if_tipo:
        qs = qs.filter(tipo=if_tipo)
    return render(request, 'financeira/transacoes.html', {'transacoes': qs, 'filtro': if_tipo})


@login_required
@conta_ativa_required
def nova_transacao(request):
    categorias_usuario(request.user)
    tipo = request.GET.get('tipo')
    tipo = tipo if tipo in ('R', 'D') else None
    if request.method == 'POST':
        form = TransacaoForm(request.POST, usuario=request.user)
        if form.is_valid():
            t = form.save(commit=False)
            t.usuario = request.user
            t.save()
            messages.success(request, 'Movimentação registrada!')
            if t.tipo == 'D':
                avisar_alertas(request, verificar_alertas(request.user, t.categoria, t.data))
            return redirect('transacoes')
    else:
        form = TransacaoForm(usuario=request.user, initial={'tipo': tipo} if tipo else None)
    titulo = {'R': 'Nova receita', 'D': 'Nova despesa'}.get(tipo, 'Nova movimentação')
    return render(request, 'financeira/form.html', {'form': form, 'titulo': titulo, 'tipo_form': 'transacao'})


@login_required
@conta_ativa_required
def editar_transacao(request, pk):
    t = get_object_or_404(Transacao, pk=pk, usuario=request.user)
    if request.method == 'POST':
        form = TransacaoForm(request.POST, instance=t, usuario=request.user)
        if form.is_valid():
            t = form.save()
            messages.success(request, 'Movimentação atualizada.')
            if t.tipo == 'D':
                avisar_alertas(request, verificar_alertas(request.user, t.categoria, t.data))
            return redirect('transacoes')
    else:
        form = TransacaoForm(instance=t, usuario=request.user)
    return render(request, 'financeira/form.html', {'form': form, 'titulo': 'Editar movimentação', 'tipo_form': 'transacao'})


@login_required
@conta_ativa_required
@require_POST
def excluir_transacao(request, pk):
    get_object_or_404(Transacao, pk=pk, usuario=request.user).delete()
    messages.info(request, 'Movimentação excluída.')
    return redirect('transacoes')


@login_required
@conta_ativa_required
def metas(request):
    qs = MetaFinanceira.objects.filter(usuario=request.user)
    if request.method == 'POST':
        form = MetaForm(request.POST)
        if form.is_valid():
            m = form.save(commit=False)
            m.usuario = request.user
            m.save()
            messages.success(request, 'Meta criada!')
            return redirect('metas')
    else:
        form = MetaForm()
    return render(request, 'financeira/metas.html', {'metas': qs, 'form': form})


@login_required
@conta_ativa_required
def editar_meta(request, pk):
    m = get_object_or_404(MetaFinanceira, pk=pk, usuario=request.user)
    if request.method == 'POST':
        form = MetaForm(request.POST, instance=m)
        if form.is_valid():
            m = form.save(commit=False)
            m.valor_atual = min(m.valor_atual, m.valor_alvo)
            m.concluida = m.valor_atual >= m.valor_alvo
            m.save()
            messages.success(request, 'Meta atualizada.')
            return redirect('metas')
    else:
        form = MetaForm(instance=m)
    return render(request, 'financeira/form.html', {'form': form, 'titulo': 'Editar meta', 'cancelar_url': 'metas'})


@login_required
@conta_ativa_required
@require_POST
def excluir_meta(request, pk):
    get_object_or_404(MetaFinanceira, pk=pk, usuario=request.user).delete()
    messages.info(request, 'Meta excluída.')
    return redirect('metas')


@login_required
@conta_ativa_required
@require_POST
def contribuir_meta(request, pk):
    m = get_object_or_404(MetaFinanceira, pk=pk, usuario=request.user)
    try:
        v = Decimal(request.POST.get('valor', '0'))
    except InvalidOperation:
        v = Decimal('0')
    if v > 0:
        m.valor_atual = min(m.valor_alvo, m.valor_atual + v)
        m.concluida = m.valor_atual >= m.valor_alvo
        m.save()
        messages.success(request, 'Progresso atualizado!')
    return redirect('metas')


@login_required
@conta_ativa_required
def limites(request):
    qs = LimiteCategoria.objects.filter(usuario=request.user)
    if request.method == 'POST':
        form = LimiteForm(request.POST, usuario=request.user)
        if form.is_valid():
            cat = form.cleaned_data['categoria']
            LimiteCategoria.objects.update_or_create(
                usuario=request.user, categoria=cat, mes=0, ano=0, defaults={'valor': form.cleaned_data['valor']})
            messages.success(request, 'Limite salvo.')
            avisar_alertas(request, verificar_alertas(request.user, cat, timezone.localdate()))
            return redirect('limites')
    else:
        form = LimiteForm(usuario=request.user)
    m = timezone.localdate().month
    y = timezone.localdate().year
    rows = []
    for l in qs:
        spent = Transacao.objects.filter(usuario=request.user, tipo='D', categoria=l.categoria,
                                         data__month=m, data__year=y).aggregate(v=Sum('valor'))['v'] or 0
        rows.append({'limite': l, 'spent': spent, 'pct': min(100, int(spent / l.valor * 100)) if l.valor else 0})
    return render(request, 'financeira/limites.html', {'form': form, 'rows': rows})


@login_required
@conta_ativa_required
def categorias(request):
    categorias_usuario(request.user)
    if request.method == 'POST':
        form = CategoriaFinanceiraForm(request.POST, usuario=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria criada.')
            return redirect('categorias_financeiras')
    else:
        form = CategoriaFinanceiraForm(usuario=request.user)
    proprias = CategoriaFinanceira.objects.filter(usuario=request.user)
    em_uso = set(Transacao.objects.filter(usuario=request.user).values_list('categoria_id', flat=True))
    return render(request, 'financeira/categorias.html', {
        'form': form, 'categorias': proprias, 'categorias_em_uso': em_uso,
        'padrao': CategoriaFinanceira.objects.filter(usuario__isnull=True),
    })


@login_required
@conta_ativa_required
def editar_categoria(request, pk):
    categoria = get_object_or_404(CategoriaFinanceira, pk=pk, usuario=request.user)
    if request.method == 'POST':
        form = CategoriaFinanceiraForm(request.POST, instance=categoria, usuario=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria atualizada.')
            return redirect('categorias_financeiras')
    else:
        form = CategoriaFinanceiraForm(instance=categoria, usuario=request.user)
    return render(request, 'financeira/categoria_form.html', {'form': form, 'titulo': 'Editar categoria'})


@login_required
@conta_ativa_required
@require_POST
def excluir_categoria(request, pk):
    categoria = get_object_or_404(CategoriaFinanceira, pk=pk, usuario=request.user)
    if Transacao.objects.filter(usuario=request.user, categoria=categoria).exists():
        messages.error(request, 'Esta categoria tem movimentações. Altere essas movimentações antes de excluí-la.')
    else:
        categoria.delete()
        messages.success(request, 'Categoria excluída.')
    return redirect('categorias_financeiras')


@login_required
@conta_ativa_required
def alertas(request):
    """Historico de alertas de limite (UC12, fluxo de excecao FE01)."""
    if request.method == 'POST':
        Alerta.objects.filter(usuario=request.user, lida=False).update(lida=True)
        return redirect('alertas')
    lista = Alerta.objects.filter(usuario=request.user).select_related('categoria')
    return render(request, 'financeira/alertas.html', {'alertas': lista})


@login_required
def simulador(request):
    result = None
    if request.method == 'POST':
        try:
            p = float(request.POST.get('principal', 0))
            taxa = float(request.POST.get('taxa', 0)) / 100
            n = int(request.POST.get('periodos', 0))
            aporte = float(request.POST.get('aporte') or 0)
            tipo = request.POST.get('tipo')
            if p > 0 and taxa >= 0 and n > 0 and aporte >= 0:
                if tipo == 'simples':
                    montante = p * (1 + taxa * n)
                    aporte = 0
                elif tipo == 'poupanca':
                    # juros compostos com aporte no fim de cada periodo
                    fator = (1 + taxa) ** n
                    montante = p * fator + (aporte * (fator - 1) / taxa if taxa else aporte * n)
                else:
                    montante = p * ((1 + taxa) ** n)
                    aporte = 0
                investido = p + aporte * n
                result = {'montante': montante, 'juros': montante - investido, 'p': p, 'taxa': taxa * 100,
                          'n': n, 'tipo': tipo, 'aporte': aporte, 'investido': investido}
        except (ValueError, OverflowError):
            pass
    return render(request, 'financeira/simulador.html', {'result': result})


@login_required
def educativo(request):
    conteudos=[{'titulo':'Organize seu dinheiro','icone':'🧭','texto':'Anote tudo que entra e sai. Acompanhar suas movimentações ajuda a perceber hábitos e tomar decisões conscientes.','dica':'Experimente registrar suas movimentações por uma semana.'},{'titulo':'Necessidades e desejos','icone':'⚖️','texto':'Necessidades são importantes para o dia a dia. Desejos podem esperar. Antes de comprar, pense se aquilo é prioridade.','dica':'Uma pausa antes de comprar pode ajudar a decidir.'},{'titulo':'Metas financeiras','icone':'🎯','texto':'Uma meta tem objetivo, valor e prazo. Dividir um objetivo em pequenas etapas torna o progresso mais visível.','dica':'Defina uma meta possível e acompanhe o progresso.'},{'titulo':'Juros','icone':'📈','texto':'Juros são valores calculados sobre um capital. No regime simples, incidem sobre o valor inicial; no composto, sobre o valor acumulado.','dica':'Use o simulador para comparar os dois modelos.'},{'titulo':'Orçamento','icone':'📊','texto':'Planejar significa comparar ganhos e gastos e reservar espaço para prioridades, objetivos e imprevistos.','dica':'Revise seu orçamento regularmente.'},{'titulo':'Consumo consciente','icone':'🌱','texto':'Pesquise, compare, reflita sobre a necessidade e considere impactos antes de consumir.','dica':'Faça uma lista antes de comprar.'}]
    return render(request, 'financeira/educativo.html', {'conteudos': conteudos})


@login_required
def parental(request):
    perfil = getattr(request.user, 'perfil', None)
    menor = eh_menor(request.user)
    vinculos = VinculoResponsavel.objects.filter(jovem=request.user)
    if request.method == 'POST':
        codigo = request.POST.get('codigo', '').strip()
        email = request.POST.get('email', '').strip().lower()
        if codigo:  # responsavel informando o codigo do convite recebido
            try:
                return redirect('aceitar_vinculo', token=UUID(codigo))
            except ValueError:
                messages.error(request, 'Código de convite inválido.')
                return redirect('parental')
        if email and menor:
            try:
                validate_email(email)
            except ValidationError:
                messages.error(request, 'Informe um e-mail válido para o responsável.')
                return redirect('parental')
            v, _ = VinculoResponsavel.objects.get_or_create(jovem=request.user, email_responsavel=email)
            if enviar_convite_responsavel(request, v):
                messages.success(request, 'Convite enviado. Se o e-mail não estiver configurado, compartilhe o código exibido abaixo.')
            else:
                messages.warning(request, 'Não foi possível enviar o e-mail. Compartilhe o código exibido abaixo com seu responsável.')
            return redirect('parental')
    monitorados = VinculoResponsavel.objects.filter(responsavel=request.user, confirmado=True).select_related('jovem')
    resumo = []
    for v in monitorados:
        t = Transacao.objects.filter(usuario=v.jovem)
        r = t.filter(tipo='R').aggregate(v=Sum('valor'))['v'] or 0
        d = t.filter(tipo='D').aggregate(v=Sum('valor'))['v'] or 0
        resumo.append({'jovem': v.jovem, 'saldo': r - d, 'transacoes': t[:5], 'vinculo': v})
    return render(request, 'financeira/parental.html', {
        'perfil': perfil, 'vinculos': vinculos, 'monitorados': resumo,
        'menor': menor, 'acordo_confirmado': conta_ativa(request.user)})


@login_required
@require_http_methods(['GET', 'POST'])
def aceitar_vinculo(request, token):
    v = get_object_or_404(VinculoResponsavel, token=token)
    if request.user.email.lower() != v.email_responsavel.lower():
        messages.error(request, 'Este convite foi enviado para outro e-mail.')
        return redirect('parental')
    if request.method == 'POST':
        if v.confirmado:
            messages.info(request, 'Este vínculo já foi confirmado.')
        else:
            v.responsavel = request.user
            v.confirmado = True
            v.save(update_fields=['responsavel', 'confirmado'])
            messages.success(request, 'Vínculo parental confirmado.')
        return redirect('parental')
    return render(request, 'financeira/confirmar_vinculo.html', {'vinculo': v})


@login_required
@require_POST
def revogar_vinculo(request, pk):
    vinculo = get_object_or_404(
        VinculoResponsavel.objects.filter(Q(jovem=request.user) | Q(responsavel=request.user)), pk=pk,
    )
    vinculo.delete()
    messages.warning(request, 'Vínculo encerrado. O jovem precisará de uma nova confirmação para reativar a conta.')
    return redirect('parental')


@login_required
def privacidade(request):
    return render(request, 'financeira/privacidade.html')
