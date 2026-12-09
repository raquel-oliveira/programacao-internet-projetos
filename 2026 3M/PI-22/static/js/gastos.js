
/*
Página Gastos:
Responsável pelo cadastro de movimentações financeiras,
exibição do histórico, filtros por categoria e mês e exclusão de lançamentos.
*/

// Aguarda o carregamento e a inicialização do sistema MeuBolso.
MeuBolso.pronto(function () {

  // Armazena o objeto principal do sistema em uma variável.
  const M = MeuBolso;

  // Captura os elementos HTML da página através de seus IDs.
  const form = document.getElementById('form-gasto');
  const campoValor = document.getElementById('valor');
  const campoData = document.getElementById('data');
  const campoCategoria = document.getElementById('categoria');
  const campoDescricao = document.getElementById('descricao');
  const filtroCategoria = document.getElementById('filtro_categoria');
  const filtroMes = document.getElementById('filtro_mes');
  const tbody = document.getElementById('lista-gastos');

  // Captura o botão responsável por enviar o formulário.
  const botao = form.querySelector('button[type="submit"]');

  // Inicializa os arrays que armazenarão as categorias e os gastos.
  let categorias = [];
  let gastos = [];

  // Preenche automaticamente o campo de data com a data atual.
  campoData.value = M.hojeISO();


  // =====================================================
  // FUNÇÃO MENSAGEMLINHA
  // Exibe mensagens dentro da tabela de gastos.
  // =====================================================

  function mensagemLinha(texto) {

    // Insere uma linha na tabela contendo a mensagem recebida.
    // colspan="6" faz a mensagem ocupar as seis colunas da tabela.
    // M.escapar protege o texto antes de inseri-lo no HTML.
    tbody.innerHTML = '<tr><td colspan="6" class="empty-state">' + M.escapar(texto) + '</td></tr>';
  }


  // =====================================================
  // FUNÇÃO PREENCHERSELECT
  // Preenche os campos de seleção com opções dinâmicas.
  // =====================================================

  function preencherSelect(select, textoInicial, itens) {

    // Guarda o valor atualmente selecionado para tentar preservá-lo.
    const atual = select.value;

    // Cria as opções do campo de seleção.
    select.innerHTML =
      '<option value="">' + M.escapar(textoInicial) + '</option>' +

      // Percorre os itens recebidos e cria uma opção para cada um.
      itens
        .map((i) => '<option value="' + M.escapar(i.valor) + '">' + M.escapar(i.rotulo) + '</option>')

        // Junta todas as opções em uma única sequência HTML.
        .join('');

    // Mantém a seleção anterior caso ela ainda exista entre as opções.
    // Caso contrário, deixa o campo sem seleção.
    select.value = itens.some((i) => String(i.valor) === atual) ? atual : '';
  }


  // =====================================================
  // FUNÇÃO PREENCHERFILTROS
  // Preenche os campos de categoria e mês.
  // =====================================================

  function preencherFiltros() {

    // Transforma as categorias em objetos com valor e rótulo.
    const itensCategoria = categorias.map((c) => ({ valor: c.id, rotulo: c.nome }));

    // Preenche o campo de categoria do formulário.
    preencherSelect(campoCategoria, 'Selecione uma categoria', itensCategoria);

    // Preenche o filtro de categoria do histórico.
    preencherSelect(filtroCategoria, 'Todas as categorias', itensCategoria);

    // Obtém os meses existentes nos registros de gastos.
    // Set elimina os meses repetidos.
 
    const meses = Array.from(new Set(gastos.map((g) => M.mesDe(g.data)).filter(Boolean)))

      // Organiza os meses em ordem crescente.
      .sort()

      // Inverte a ordem para mostrar primeiro os meses mais recentes.
      .reverse();

    // Preenche o filtro de mês com os meses encontrados.
    preencherSelect(
      filtroMes,
      'Todos os meses',

      // Transforma cada mês em uma opção.
      // M.nomeMes converte o identificador do mês em um nome legível.
      meses.map((m) => ({ valor: m, rotulo: M.nomeMes(m) }))
    );
  }


  // =====================================================
  // FUNÇÃO DESENHAR
  // Exibe os gastos na tabela e aplica os filtros.
  // =====================================================

  function desenhar() {

    // Cria um mapa para relacionar os IDs das categorias aos seus nomes.
    const mapa = M.mapaCategorias(categorias);

    // Filtra os gastos conforme a categoria e o mês selecionados.
    // Também organiza os resultados do mais recente para o mais antigo.
    const filtrados = M.maisRecentesPrimeiro(
      gastos.filter(

        // Mantém o lançamento quando:
        // Não existe filtro de categoria ou a categoria corresponde.
        // Não existe filtro de mês ou o mês corresponde.
        (g) =>
          (!filtroCategoria.value || String(M.categoriaId(g)) === filtroCategoria.value) &&
          (!filtroMes.value || M.mesDe(g.data) === filtroMes.value)
      )
    );

    // Verifica se existem registros após a aplicação dos filtros.
    if (!filtrados.length) {

      // Exibe uma mensagem diferente dependendo da existência de gastos.
      mensagemLinha(gastos.length ? 'Nenhum gasto neste filtro.' : 'Nenhum gasto cadastrado ainda.');
      return;
    }

    // Percorre os lançamentos filtrados para construir as linhas da tabela.
    tbody.innerHTML = filtrados
      .map((g) => {

        // Verifica se o lançamento atual é uma receita.
        const receita = M.ehReceita(g);

        // Retorna o HTML que representa uma linha da tabela.
        return (
          '<tr>' +

          // Exibe a data formatada do lançamento.
          '<td>' + M.formatarData(g.data) + '</td>' +

          // Exibe o nome da categoria correspondente.
          '<td>' + M.escapar(M.nomeCategoria(g, mapa)) + '</td>' +

          // Exibe a descrição do lançamento.
          '<td>' + M.escapar(g.descricao) + '</td>' +

          // Exibe o valor financeiro.
          // Se for receita, aplica a cor de sucesso.
          '<td class="num"' + (receita ? ' style="color:var(--success)"' : '') + '>' +

          // Adiciona o sinal de positivo quando for uma receita.
          (receita ? '+ ' : '') + M.formatarMoeda(g.valor) + '</td>' +

          // Exibe o status do lançamento, caso exista.
          // Caso contrário, apresenta um traço.
          '<td>' + (g.status ? '<span class="tag">' + M.escapar(g.status) + '</span>' : '—') + '</td>' +

          // Cria o botão de exclusão e armazena o ID do lançamento
          // no atributo data-excluir.
          '<td class="actions"><button type="button" class="btn btn-danger btn-sm" data-excluir="' + Number(g.id) + '">Excluir</button></td>' +

          '</tr>'
        );
      })

      // Junta todas as linhas em uma única sequência HTML.
      .join('');
  }


  // =====================================================
  // FUNÇÃO CARREGAR
  // Busca as categorias e os lançamentos na API.
  // =====================================================

  async function carregar() {
    try {

      // Executa simultaneamente as consultas de categorias e gastos.
      const resultados = await Promise.all([
        M.listar(M.urls.categorias + '?tipo=despesa'),
        M.listar(M.urls.gastos),
    
      ]);

      // Armazena as categorias recebidas da API.
      categorias = resultados[0];

      // Armazena os lançamentos financeiros recebidos da API.
      gastos = resultados[1];
      console.log('Categorias recebidas:', resultados[0]);
      console.log('Gastos recebidos:', resultados[1]);

      console.log('Categorias é array?', Array.isArray(categorias));
      console.log('Gastos é array?', Array.isArray(gastos));
    } catch (e) {

      // Exibe uma mensagem caso ocorra algum erro na consulta.
      mensagemLinha(e.message);
      return;
    }
      console.log('categorias:', categorias);
      console.log('gastos:', gastos);   
    // Atualiza os campos de seleção com os dados recebidos.
    preencherFiltros();

    // Atualiza a tabela com os lançamentos.
    desenhar();
  }


  // =====================================================
  // EVENTO DE CADASTRO
  // Executado quando o usuário envia o formulário.
  // =====================================================

  form.addEventListener('submit', async function (evento) {

    // Impede que o formulário recarregue a página.
    evento.preventDefault();

    // Converte o valor informado para número.
    const valor = Number(campoValor.value);

    // Obtém a descrição e remove os espaços extras.
    const descricao = campoDescricao.value.trim();

    // Verifica se o valor informado é maior que zero.
    if (!(valor > 0)) return M.toast('Informe um valor maior que zero.');

    // Verifica se a data foi preenchida.
    if (!campoData.value) return M.toast('Informe a data.');

    // Verifica se uma categoria foi selecionada.
    if (!campoCategoria.value) return M.toast('Escolha uma categoria.');

    // Verifica se a descrição foi preenchida.
    if (!descricao) return M.toast('Informe uma descrição.');

    // Desativa o botão para evitar envios repetidos.
    botao.disabled = true;

    try {

      // Envia os dados do lançamento para a API através do método POST.
      await M.api(M.urls.gastos, {
        method: 'POST',

        // Corpo da requisição contendo os dados do lançamento.
        body: {
          valor: valor,
          data: campoData.value,
          categoria: Number(campoCategoria.value),
          descricao: descricao,
        },
      });

      // Limpa os campos de valor e descrição após o cadastro.
      campoValor.value = '';
      campoDescricao.value = '';

      // Coloca o cursor novamente no campo de valor.
      campoValor.focus();

      // Exibe uma mensagem confirmando o cadastro.
      M.toast('Gasto salvo.', 'sucesso');

      // Atualiza os dados exibidos na página.
      await carregar();

    } catch (e) {

      // Exibe a mensagem caso ocorra algum erro no cadastro.
      M.toast(e.message);

    } finally {

      // Reativa o botão independentemente do resultado da operação.
      botao.disabled = false;
    }
  });


  // =====================================================
  // EVENTO DE EXCLUSÃO
  // Executado quando o usuário clica em Excluir.
  // =====================================================

  tbody.addEventListener('click', async function (evento) {

    // Identifica se o elemento clicado ou algum elemento
    // acima dele possui o atributo data-excluir.
    const alvo = evento.target.closest('[data-excluir]');

    // Se o clique não aconteceu em um botão de exclusão, encerra.
    if (!alvo) return;

    // Solicita confirmação antes de excluir o lançamento.
    // Se o usuário cancelar, a exclusão não será realizada.
    if (!confirm('Excluir este lançamento?')) return;

    // Desativa o botão para evitar múltiplos cliques.
    alvo.disabled = true;

    try {

      // Envia uma requisição DELETE para excluir o lançamento.
      // O ID é obtido através do atributo data-excluir.
      await M.api(M.urls.gastos + alvo.dataset.excluir + '/', { method: 'DELETE' });

      // Exibe uma mensagem confirmando a exclusão.
      M.toast('Lançamento excluído.', 'sucesso');

      // Atualiza a tabela após a exclusão.
      await carregar();

    } catch (e) {

      // Reativa o botão caso ocorra algum erro.
      alvo.disabled = false;

      // Exibe a mensagem de erro.
      M.toast(e.message);
    }
  });


  // =====================================================
  // EVENTOS DOS FILTROS
  // Atualizam a tabela quando os filtros são modificados.
  // =====================================================

  // Executa a função desenhar quando a categoria selecionada mudar.
  filtroCategoria.addEventListener('change', desenhar);

  // Executa a função desenhar quando o mês selecionado mudar.
  filtroMes.addEventListener('change', desenhar);


  // Executa o carregamento inicial dos dados da página.
  carregar();

});
