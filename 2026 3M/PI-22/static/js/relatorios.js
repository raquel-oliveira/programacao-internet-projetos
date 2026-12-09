
/*
Página Relatórios:
Apresenta gráficos de despesas e receitas por categoria
e por mês, além de permitir exportação CSV e PDF.
*/

MeuBolso.pronto(async function () {

  // Objeto principal do sistema.
  const M = MeuBolso;

  // Elementos dos gráficos de despesas.
  const pizza = document.getElementById('grafico-pizza');
  const legenda = document.getElementById('legenda-categorias');
  const barras = document.getElementById('grafico-meses');

  // Elementos dos gráficos de receitas.
  const pizzaReceitas = document.getElementById('grafico-pizza-receitas');
  const legendaReceitas = document.getElementById('legenda-receitas');
  const barrasReceitas = document.getElementById('grafico-meses-receitas');

  // Cores utilizadas nos gráficos.
  const CORES = [
    '#2f6f5e', '#d9822b', '#4a6fa5', '#b5485d',
    '#7b6cb0', '#c9a227', '#3f9aa8', '#8a8f98'
  ];

  const ALTURA_MAX_BARRA = 100;
  const MAX_MESES = 12;

  // Variáveis que armazenam os dados recebidos da API.
  let categorias;
  let despesas;
  let receitas;
  let lancamentos;

  // Busca categorias, despesas e receitas simultaneamente.
  try {

    const resultados = await Promise.all([
      M.listar(M.urls.categorias),
      M.listar(M.urls.gastos),
      M.listar(M.urls.receitas)
    ]);

    categorias = resultados[0];
    despesas = resultados[1];
    receitas = resultados[2];

    // Junta os dois tipos de movimentação para a exportação.
    lancamentos = [...despesas, ...receitas];

  } catch (e) {

    // Apresenta erros nos espaços dos gráficos.
    legenda.innerHTML = '<li>' + M.escapar(e.message) + '</li>';
    legendaReceitas.innerHTML = '<li>' + M.escapar(e.message) + '</li>';

    barras.innerHTML = '<p class="empty-state">' + M.escapar(e.message) + '</p>';
    barrasReceitas.innerHTML = '<p class="empty-state">' + M.escapar(e.message) + '</p>';

    return;
  }

  // Cria o mapa de categorias para identificar seus nomes.
  const mapa = M.mapaCategorias(categorias);

  // Executa a construção dos quatro gráficos.
  desenharPizza(pizza, legenda, despesas, 'Nenhuma despesa cadastrada.');
  desenharPizza(pizzaReceitas, legendaReceitas, receitas, 'Nenhuma receita cadastrada.');

  desenharBarras(barras, despesas, 'Nenhuma despesa cadastrada.');
  desenharBarras(barrasReceitas, receitas, 'Nenhuma receita cadastrada.');

  // Ativa os botões de exportação.
  ligarExportacao();


  // =====================================================
  // GRÁFICOS DE PIZZA
  // =====================================================

  function desenharPizza(elementoPizza, elementoLegenda, registros, mensagemVazia) {

    // Armazena o total de cada categoria.
    const totais = new Map();

    registros.forEach((g) => {

      const nome = M.nomeCategoria(g, mapa);

      totais.set(
        nome,
        (totais.get(nome) || 0) + Number(g.valor || 0)
      );

    });

    // Organiza os valores do maior para o menor.
    const dados = Array.from(totais, (par) => ({
      nome: par[0],
      valor: par[1]
    })).sort((a, b) => b.valor - a.valor);

    // Calcula o total geral.
    const total = dados.reduce((soma, d) => soma + d.valor, 0);

    // Verifica se existem registros.
    if (!dados.length || total <= 0) {

      elementoPizza.style.background = '';
      elementoLegenda.innerHTML = '<li>' + mensagemVazia + '</li>';

      return;
    }

    // Calcula as fatias do gráfico.
    let acumulado = 0;

    const fatias = dados.map((d, i) => {

      const inicio = acumulado;

      acumulado += (d.valor / total) * 100;

      return CORES[i % CORES.length] +
        ' ' + inicio.toFixed(2) + '% ' +
        acumulado.toFixed(2) + '%';

    });

    // Desenha o gráfico de pizza.
    elementoPizza.style.background =
      'conic-gradient(' + fatias.join(', ') + ')';

    elementoPizza.setAttribute('role', 'img');

    // Define uma descrição acessível para o gráfico.
    elementoPizza.setAttribute(
      'aria-label',
      dados.map((d) =>
        d.nome + ' ' + ((d.valor / total) * 100).toFixed(0) + '%'
      ).join(', ')
    );

    // Cria a legenda com os valores de cada categoria.
    elementoLegenda.innerHTML = dados.map((d, i) => {

      const porcentagem = ((d.valor / total) * 100)
        .toFixed(1)
        .replace('.', ',');

      return (
        '<li>' +
          '<span class="dot" style="background:' +
            CORES[i % CORES.length] +
          '"></span>' +

          M.escapar(d.nome) +

          '<span class="val">' +
            M.formatarMoeda(d.valor) +
            ' (' + porcentagem + '%)' +
          '</span>' +
        '</li>'
      );

    }).join('');

  }


  // =====================================================
  // GRÁFICOS DE BARRAS POR MÊS
  // =====================================================

  function desenharBarras(elemento, registros, mensagemVazia) {

    // Armazena o total de cada mês.
    const porMes = new Map();

    registros.forEach((g) => {

      const mes = M.mesDe(g.data);

      if (!mes) return;

      porMes.set(
        mes,
        (porMes.get(mes) || 0) + Number(g.valor || 0)
      );

    });

    // Organiza os meses cronologicamente.
    const meses = Array.from(porMes.keys())
      .sort()
      .slice(-MAX_MESES);

    // Verifica se existem registros.
    if (!meses.length) {

      elemento.innerHTML =
        '<p class="empty-state">' + mensagemVazia + '</p>';

      return;
    }

    // Identifica o maior valor para calcular as alturas.
    const maior = Math.max.apply(
      null,
      meses.map((m) => porMes.get(m))
    );

    // Monta as barras.
    elemento.innerHTML = meses.map((mes) => {

      const valor = porMes.get(mes);

      const altura = Math.max(
        2,
        Math.round((valor / maior) * ALTURA_MAX_BARRA)
      );

      return (

        '<div class="col">' +

          '<span style="font-size:11px;white-space:nowrap">' +
            M.formatarMoeda(valor) +
          '</span>' +

          '<div class="bar" title="' +
            M.escapar(M.nomeMes(mes)) +
            ': ' + M.formatarMoeda(valor) +
          '" style="height:' + altura + 'px"></div>' +

          '<span>' + M.nomeMes(mes) + '</span>' +

        '</div>'

      );

    }).join('');

  }


  // =====================================================
  // EXPORTAÇÃO CSV
  // =====================================================

  function celulaCsv(valor) {

    let texto = String(valor == null ? '' : valor);

    // Evita que o Excel interprete o texto como fórmula.
    if (/^[=+\-@]/.test(texto)) {
      texto = "'" + texto;
    }

    return '"' + texto.replace(/"/g, '""') + '"';

  }


  function exportarCsv() {

    if (!lancamentos.length) {
      return M.toast('Não há lançamentos para exportar.');
    }

    // Cabeçalho da planilha.
    const linhas = [
      ['Data', 'Tipo', 'Categoria', 'Descrição', 'Valor']
    ];

    // Inclui receitas e despesas no mesmo arquivo.
    M.maisRecentesPrimeiro(lancamentos).forEach((g) => {

      linhas.push([

        M.formatarData(g.data),

        M.ehReceita(g) ? 'Receita' : 'Despesa',

        M.nomeCategoria(g, mapa),

        g.descricao,

        Number(g.valor || 0).toFixed(2).replace('.', ',')

      ]);

    });

    // Converte os dados para CSV.
    const csv = '\ufeff' +
      linhas.map((l) => l.map(celulaCsv).join(';')).join('\r\n');

    // Cria o arquivo para download.
    const url = URL.createObjectURL(
      new Blob([csv], { type: 'text/csv;charset=utf-8;' })
    );

    const link = document.createElement('a');

    link.href = url;
    link.download = 'meu-bolso-relatorios-' + M.hojeISO() + '.csv';

    document.body.appendChild(link);
    link.click();
    link.remove();

    URL.revokeObjectURL(url);

  }


  // =====================================================
  // ATIVAÇÃO DOS BOTÕES DE EXPORTAÇÃO
  // =====================================================

  function ligarExportacao() {

    const botaoCsv = document.getElementById('btn-exportar-csv');
    const botaoPdf = document.getElementById('btn-exportar-pdf');

    // Ativa a exportação CSV.
    if (botaoCsv) {
      botaoCsv.addEventListener('click', exportarCsv);
    }

    // O PDF utiliza a impressão do navegador.
    if (botaoPdf) {
      botaoPdf.addEventListener('click', () => window.print());
    }

  }

});
