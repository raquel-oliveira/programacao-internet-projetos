
/* Página Resumo: totais do mês, alertas e últimos lançamentos. */

MeuBolso.pronto(async function () {

  const M = MeuBolso;

  const elSaldo = document.getElementById('saldo-mes');
  const elReceitas = document.getElementById('total-receitas');
  const elDespesas = document.getElementById('total-despesas');
  const elQuantidade = document.getElementById('quantidade-lancamentos');
  const elAlerta = document.getElementById('alerta-resumo');
  const tbody = document.getElementById('lista-ultimos-gastos');

  // Esconde o aviso enquanto os dados são carregados.
  const cardAlerta = elAlerta.closest('.card') || elAlerta;
  cardAlerta.style.display = 'none';

  function mensagemTabela(texto) {
    tbody.innerHTML =
      '<tr><td colspan="4" class="empty-state">' +
      M.escapar(texto) +
      '</td></tr>';
  }

  function mostrarAlerta(mensagens, grave) {
    if (!mensagens.length) {
      cardAlerta.style.display = 'none';
      return;
    }

    elAlerta.classList.toggle('danger', !!grave);
    elAlerta.classList.toggle('warn', !grave);

    elAlerta.innerHTML =
      '<strong>Atenção!</strong> ' +
      mensagens.map(M.escapar).join(' ');

    cardAlerta.style.display = '';
  }

  // Busca categorias, despesas e receitas.
  let categorias;
  let gastos;
  let receitas;

  try {
    const resultados = await Promise.all([
      M.listar(M.urls.categorias),
      M.listar(M.urls.gastos),
      M.listar(M.urls.receitas)
    ]);

    categorias = resultados[0];
    gastos = resultados[1];
    receitas = resultados[2];

  } catch (e) {
    mensagemTabela(e.message);
    return;
  }

  // Junta despesas e receitas em uma única lista.
  const lancamentos = [...gastos, ...receitas];

  // Identifica o mês atual.
  const mesAtual = M.mesDe(M.hojeISO());

  // Seleciona somente os lançamentos do mês atual.
  const doMes = lancamentos.filter(
    (g) => M.mesDe(g.data) === mesAtual
  );

  // Separa receitas e despesas.
  const receitasDoMes = doMes.filter(M.ehReceita);
  const despesasDoMes = doMes.filter((g) => !M.ehReceita(g));

  // Calcula os totais.
  const totalReceitas = M.somar(receitasDoMes);
  const totalDespesas = M.somar(despesasDoMes);

  // Calcula o saldo: receitas menos despesas.
  const saldo = totalReceitas - totalDespesas;

  // Atualiza os valores dos cartões.
  elReceitas.textContent = M.formatarMoeda(totalReceitas);
  elDespesas.textContent = M.formatarMoeda(totalDespesas);
  elSaldo.textContent = M.formatarMoeda(saldo);

  // Atualiza a aparência do saldo.
  const carimbo = elSaldo.closest('.stamp');

  if (carimbo) {
    carimbo.classList.toggle('negativo', saldo < 0);
  }

  // Conta receitas e despesas do mês.
  elQuantidade.textContent = String(doMes.length);

  // =====================================================
  // ALERTAS
  // =====================================================

  const avisos = [];

  if (!doMes.length) {

    avisos.push('Você ainda não cadastrou nenhuma movimentação neste mês.');

  } else {

    // Soma as despesas por categoria.
    const gastoPorCategoria = new Map();

    despesasDoMes.forEach((g) => {

      const chave = String(M.categoriaId(g));

      gastoPorCategoria.set(
        chave,
        (gastoPorCategoria.get(chave) || 0) + Number(g.valor || 0)
      );
    });

    const estouradas = [];
    const proximas = [];

    // Verifica os limites somente das categorias de despesa.
    categorias.forEach((c) => {

      if (c.tipo !== 'despesa') return;

      const limite =
        c.limite == null || c.limite === ''
          ? 0
          : Number(c.limite);

      if (!(limite > 0)) return;

      const usado = gastoPorCategoria.get(String(c.id)) || 0;

      if (usado > limite) {
        estouradas.push(c.nome);
      } else if (usado >= limite * 0.8) {
        proximas.push(c.nome);
      }
    });

    if (estouradas.length) {
      avisos.push(
        'Limite mensal excedido em: ' +
        estouradas.join(', ') + '.'
      );
    }

    if (proximas.length) {
      avisos.push(
        'Perto do limite (80% ou mais): ' +
        proximas.join(', ') + '.'
      );
    }

    if (totalReceitas > 0 && saldo < 0) {
      avisos.push('Suas despesas superam as receitas do mês.');
    }
  }

  mostrarAlerta(
    avisos,
    avisos.some((a) => /excedido|superam/.test(a))
  );

  // =====================================================
  // ÚLTIMOS LANÇAMENTOS
  // =====================================================

  // Junta receitas e despesas e ordena pelas datas.
  const recentes = M.maisRecentesPrimeiro(lancamentos).slice(0, 5);

  if (!recentes.length) {
    mensagemTabela('Nenhum lançamento cadastrado ainda.');
    return;
  }

  const mapa = M.mapaCategorias(categorias);

  tbody.innerHTML = recentes
    .map((g) => {

      const ehReceita = M.ehReceita(g);

      return (
        '<tr>' +

        '<td>' + M.formatarData(g.data) + '</td>' +

        '<td>' +
        M.escapar(M.nomeCategoria(g, mapa)) +
        '</td>' +

        '<td>' +
        M.escapar(g.descricao) +
        '</td>' +

       // Define a cor e o sinal conforme o tipo da movimentação.
'<td class="num" style="color:' +
      (M.ehReceita(g) ? 'var(--success)' : 'var(--danger)') + '">' +

      (M.ehReceita(g) ? '+ ' : '- ') +

      M.formatarMoeda(g.valor) +

'</td>' +

        '</tr>'
      );
    })
    .join('');

});
