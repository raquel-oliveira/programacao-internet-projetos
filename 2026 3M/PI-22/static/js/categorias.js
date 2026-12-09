
/*
Página Categorias:
Responsável por listar, cadastrar e excluir categorias,
além de mostrar o progresso dos limites de despesas no mês.
*/

// Aguarda o carregamento e a inicialização do sistema MeuBolso.
MeuBolso.pronto(function () {

  // Armazena o objeto principal do sistema em uma variável.
  const M = MeuBolso;

  // Captura os elementos HTML da página através de seus IDs.
  const form = document.getElementById('form-categoria');
  const campoNome = document.getElementById('nome_categoria');
  const campoLimite = document.getElementById('limite_categoria');
  const lista = document.getElementById('lista-categorias');

  // Captura o botão responsável por enviar o formulário.
  const botao = form.querySelector('button[type="submit"]');


  // =====================================================
  // FUNÇÃO CARREGAR
  // Busca as categorias, despesas e receitas na API.
  // =====================================================

  async function carregar() {
    try {

      // Executa as três consultas simultaneamente.
      const [categorias, gastos, receitas] = await Promise.all([
        M.listar(M.urls.categorias),
        M.listar(M.urls.gastos),
        M.listar(M.urls.receitas),
      ]);

      // Envia os dados para a função responsável pelos cartões.
      desenhar(categorias, gastos, receitas);

    } catch (e) {

      // Exibe uma mensagem caso aconteça algum erro.
      lista.innerHTML =
        '<p class="empty-state">' + M.escapar(e.message) + '</p>';
    }
  }


  // =====================================================
  // FUNÇÃO DESENHAR
  // Organiza os dados e cria os cartões das categorias.
  // =====================================================

  function desenhar(categorias, despesas, receitas) {

    // Verifica se existe alguma categoria cadastrada.
    if (!categorias.length) {
      lista.innerHTML =
        '<p class="empty-state">Nenhuma categoria cadastrada ainda.</p>';
      return;
    }

    // Obtém o mês e o ano atuais.
    const mesAtual = M.mesDe(M.hojeISO());

    // Cria Maps para armazenar os totais por categoria.
    const gastoPorCategoria = new Map();
    const receitaPorCategoria = new Map();


    // -----------------------------------------------------
    // SOMA DAS DESPESAS DO MÊS
    // -----------------------------------------------------

    despesas
      .filter((g) => M.mesDe(g.data) === mesAtual)
      .forEach((g) => {

        // Obtém o ID da categoria.
        const chave = String(M.categoriaId(g));

        // Soma o valor da despesa na categoria correspondente.
        gastoPorCategoria.set(
          chave,
          (gastoPorCategoria.get(chave) || 0) + Number(g.valor || 0)
        );
      });


    // -----------------------------------------------------
    // SOMA DAS RECEITAS DO MÊS
    // -----------------------------------------------------

    receitas
      .filter((g) => M.mesDe(g.data) === mesAtual)
      .forEach((g) => {

        // Obtém o ID da categoria.
        const chave = String(M.categoriaId(g));

        // Soma o valor da receita na categoria correspondente.
        receitaPorCategoria.set(
          chave,
          (receitaPorCategoria.get(chave) || 0) + Number(g.valor || 0)
        );
      });


    // -----------------------------------------------------
    // CONSTRUÇÃO DOS CARTÕES
    // -----------------------------------------------------

    lista.innerHTML = categorias

      .map((c) => {

        // Recupera os totais da categoria atual.
        const gasto = gastoPorCategoria.get(String(c.id)) || 0;
        const receita = receitaPorCategoria.get(String(c.id)) || 0;

        // Verifica se a categoria é uma receita.
        const ehReceita = c.tipo === 'receita';

        // Define o valor que será apresentado no cartão.
        const total = ehReceita ? receita : gasto;

        // Obtém o limite cadastrado.
        const limite =
          c.limite == null || c.limite === ''
            ? null
            : Number(c.limite);

        // Somente categorias de despesas podem ter limite.
        const temLimite =
          !ehReceita && limite !== null && limite > 0;

        // Verifica se a despesa ultrapassou o limite.
        const estourou = temLimite && gasto > limite;


        // -----------------------------------------------------
        // TEXTO DO CARTÃO
        // -----------------------------------------------------

        // Define o texto conforme o tipo da categoria.
        let detalhe = ehReceita
          ? 'Recebido no mês: ' + M.formatarMoeda(total)
          : 'Gasto no mês: ' + M.formatarMoeda(total);


        // Inicializa a variável da barra de progresso.
        let barra = '';


        // -----------------------------------------------------
        // BARRA DE PROGRESSO DAS DESPESAS
        // -----------------------------------------------------

        if (temLimite) {

          // Calcula a porcentagem do limite utilizado.
          const pct = Math.min(100, (gasto / limite) * 100);

          // Define a classe visual da barra.
          const classe = estourou
            ? ' over'
            : pct >= 80
              ? ' warn'
              : '';

          // Adiciona o limite ao texto.
          detalhe += ' · Limite: ' + M.formatarMoeda(limite);

          // Cria a barra de progresso.
          barra =
            '<div class="progress-bar' + classe +
            '" style="margin-top:10px" role="progressbar" ' +
            'aria-valuemin="0" aria-valuemax="100" aria-valuenow="' +
            Math.round(pct) + '">' +

            '<div style="width:' + pct.toFixed(1) + '%"></div></div>' +

            // Exibe um alerta caso o limite seja ultrapassado.
            (estourou
              ? '<p style="margin:6px 0 0;font-size:12px;color:var(--danger)">Limite excedido</p>'
              : '');

        } else if (!ehReceita) {

          // Informa que a despesa não possui limite cadastrado.
          detalhe += ' · Sem limite';
        }


        // -----------------------------------------------------
        // HTML DO CARTÃO
        // -----------------------------------------------------

        return (

          '<div class="card">' +

          // Cabeçalho com nome e botão de exclusão.
          '<div style="display:flex;justify-content:space-between;align-items:center;gap:12px">' +

          // Nome da categoria.
          '<h3 style="margin:0;font-size:16px">' +
          M.escapar(c.nome) +
          '</h3>' +

          // Botão de exclusão.
          '<button type="button" class="btn btn-danger btn-sm" data-excluir="' +
          Number(c.id) + '">Excluir</button>' +

          '</div>' +

          // Detalhes financeiros da categoria.
          '<p style="margin:8px 0 0;font-size:13px;opacity:.75">' +
          detalhe +
          '</p>' +

          // Barra de progresso, quando aplicável.
          barra +

          '</div>'
        );
      })

      // Junta todos os cartões em uma única sequência HTML.
      .join('');
  }


  // =====================================================
  // EVENTO DE CADASTRO
  // Executado quando o usuário envia o formulário.
  // =====================================================

  form.addEventListener('submit', async function (evento) {

    // Impede que o formulário recarregue a página.
    evento.preventDefault();

    // Obtém o nome informado.
    const nome = campoNome.value.trim();

    // Verifica se o nome foi preenchido.
    if (!nome) {
      M.toast('Informe o nome da categoria.');
      return;
    }

    // Obtém o limite informado.
    const limite =
      campoLimite.value === ''
        ? null
        : Number(campoLimite.value);

    // Verifica se o limite é inválido ou negativo.
    if (limite !== null && (Number.isNaN(limite) || limite < 0)) {
      M.toast('O limite precisa ser um valor positivo.');
      return;
    }

    // Obtém o tipo selecionado.
    const tipo = document.getElementById('tipo_de_categoria').value;

    // Desativa o botão para evitar envios repetidos.
    botao.disabled = true;

    try {

      // Envia os dados da categoria para a API.
      await M.api(M.urls.categorias, {
        method: 'POST',
        body: {
          nome: nome,
          tipo: tipo,
          limite: limite
        }
      });

      // Limpa os campos do formulário.
      form.reset();

      // Exibe uma mensagem de sucesso.
      M.toast('Categoria adicionada.', 'sucesso');

      // Atualiza a lista de categorias.
      await carregar();

    } catch (e) {

      // Exibe a mensagem de erro.
      M.toast(e.message);

    } finally {

      // Reativa o botão.
      botao.disabled = false;
    }
  });


  // =====================================================
  // EVENTO DE EXCLUSÃO
  // Executado quando o usuário clica em Excluir.
  // =====================================================

  lista.addEventListener('click', async function (evento) {

    // Identifica o botão de exclusão clicado.
    const alvo = evento.target.closest('[data-excluir]');

    // Encerra se o clique não foi em um botão de exclusão.
    if (!alvo) return;

    // Solicita confirmação antes de excluir.
    if (!confirm('Excluir esta categoria? Os gastos ligados a ela podem ser afetados.')) {
      return;
    }

    // Desativa o botão para evitar múltiplos cliques.
    alvo.disabled = true;

    try {

      // Envia a requisição DELETE para a API.
      await M.api(
        M.urls.categorias + alvo.dataset.excluir + '/',
        { method: 'DELETE' }
      );

      // Exibe uma mensagem de sucesso.
      M.toast('Categoria excluída.', 'sucesso');

      // Atualiza a lista após a exclusão.
      await carregar();

    } catch (e) {

      // Reativa o botão caso ocorra um erro.
      alvo.disabled = false;

      // Exibe a mensagem de erro.
      M.toast(e.message);
    }
  });


  // Carrega as categorias assim que a página é inicializada.
  carregar();

});
