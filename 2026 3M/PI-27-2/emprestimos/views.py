
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Emprestimo
from .forms import EmprestimoForm, DevolucaoForm


def index(request):
    aba = request.GET.get('aba', 'emprestimos')

    if aba not in ('emprestimos', 'devolucoes'):
        aba = 'emprestimos'

    if request.method == 'POST':
        acao = request.POST.get('acao')

        if acao == 'emprestar':
            form = EmprestimoForm(request.POST)

            if form.is_valid():
                form.save()
                messages.success(
                    request, 'Empréstimo registrado com sucesso!'
                )
            else:
                messages.error(
                    request, 'Preencha corretamente todos os campos.'
                )

            return redirect('/?aba=emprestimos')

        elif acao == 'devolver':
            emprestimo_id = request.POST.get('emprestimo_id', '')

            emprestimo = None

            if emprestimo_id.isdecimal():
                emprestimo = Emprestimo.objects.filter(
                    id=emprestimo_id,
                    data_devolucao__isnull=True
                ).first()

            if emprestimo:
                form = DevolucaoForm(
                    request.POST, instance=emprestimo
                )

                if (
                    form.is_valid()
                    and form.cleaned_data.get('data_devolucao')
                    and form.cleaned_data.get('estado_devolucao')
                ):
                    form.save()
                    messages.success(
                        request, 'Devolução registrada com sucesso!'
                    )
                else:
                    messages.error(
                        request, 'Preencha corretamente a data e o estado do material.'
                    )
            else:
                messages.error(
                    request, 'Empréstimo não encontrado ou já devolvido.'
                )

            return redirect('/?aba=devolucoes')

    registros = Emprestimo.objects.all().order_by('-id')

    pendentes = registros.filter(
        data_devolucao__isnull=True
    )

    contexto = {
        'aba': aba,
        'registros': registros,
        'pendentes': pendentes,
        'total': registros.count(),
        'em_aberto': pendentes.count(),
    }

    return render(request, 'index.html', contexto)
