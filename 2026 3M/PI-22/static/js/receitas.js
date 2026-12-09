/* Página Receitas: lista, cria e exclui receitas, com filtros por categoria e mês. */
MeuBolso.pronto(function () {
  const M = MeuBolso;

  const URL_RECEITAS = M.urls.receitas || '/api/receitas/';
  const URL_CATEGORIAS = M.urls.categorias + '?tipo=receita';

  const form = document.getElementById('form-receita');
  const campoValor = document.getElementById('valor');
  const campoData = document.getElementById('data');
  const campoCategoria = document.getElementById('categoria');
  const campoDescricao = document.getElementById('descricao');
  const filtroCategoria = document.getElementById('filtro_categoria');
  const filtroMes = document.getElementById('filtro_mes');
  const corpo = document.getElementById('lista-receitas');
  const botao = form.querySelector('button[type="submit"]');

  let categorias = [];
  let receitas = [];

  function nomeCategoria(id) {
    const c = categorias.find((x) => x.id === id);
    return c ? c.nome : '—';
  }

  function dataBr(iso) {
    const partes = String(iso).split('-');
    return partes[2] + '/' + partes[1] + '/' + partes[0];
  }

  function preencherCategorias() {
    const selecionadaForm = campoCategoria.value;
    const selecionadaFiltro = filtroCategoria.value;

    campoCategoria.innerHTML = '<option value="">Selecione uma categoria</option>';
    filtroCategoria.innerHTML = '<option value="">Todas as categorias</option>';

    categorias.forEach((c) => {
      campoCategoria.add(new Option(c.nome, c.id));
      filtroCategoria.add(new Option(c.nome, c.id));
    });

    campoCategoria.value = selecionadaForm;
    filtroCategoria.value = selecionadaFiltro;
  }

  function preencherMeses() {
    const atual = filtroMes.value;
    const meses = [...new Set(receitas.map((r) => r.data.slice(0, 7)))].sort().reverse();

    filtroMes.innerHTML = '<option value="">Todos os meses</option>';
    meses.forEach((m) => {
      const partes = m.split('-');
      filtroMes.add(new Option(partes[1] + '/' + partes[0], m));
    });
    filtroMes.value = atual;
  }

  function desenhar() {
    const cat = filtroCategoria.value;
    const mes = filtroMes.value;

    const filtradas = receitas
      .filter((r) => !cat || String(r.categoria) === cat)
      .filter((r) => !mes || r.data.startsWith(mes));

    if (!filtradas.length) {
      corpo.innerHTML =
        '<tr><td colspan="5" class="empty-state">Nenhuma receita cadastrada.</td></tr>';
      return;
    }

    corpo.innerHTML = filtradas
      .map(
        (r) =>
          '<tr>' +
          '<td>' + dataBr(r.data) + '</td>' +
          '<td>' + M.escapar(nomeCategoria(r.categoria)) + '</td>' +
          '<td>' + M.escapar(r.descricao) + '</td>' +
          '<td class="num">' + M.formatarMoeda(Number(r.valor)) + '</td>' +
          '<td><button type="button" class="btn btn-danger btn-sm" data-excluir="' +
          Number(r.id) + '">Excluir</button></td>' +
          '</tr>'
      )
      .join('');
  }

  async function carregar() {
    try {
      const resultado = await Promise.all([
        M.listar(URL_CATEGORIAS),
        M.listar(URL_RECEITAS),
      ]);
      categorias = resultado[0];
      receitas = resultado[1];
      preencherCategorias();
      preencherMeses();
      desenhar();
    } catch (e) {
      corpo.innerHTML =
        '<tr><td colspan="5" class="empty-state">' + M.escapar(e.message) + '</td></tr>';
    }
  }

  form.addEventListener('submit', async function (evento) {
    evento.preventDefault();

    if (!campoCategoria.value) {
      M.toast('Escolha uma categoria de receita. Crie uma na aba Categorias, se precisar.');
      return;
    }

    botao.disabled = true;
    try {
      await M.api(URL_RECEITAS, {
        method: 'POST',
        body: {
          valor: campoValor.value,
          data: campoData.value,
          categoria: campoCategoria.value,
          descricao: campoDescricao.value.trim(),
        },
      });
      form.reset();
      campoData.value = M.hojeISO();
      M.toast('Receita salva.', 'sucesso');
      await carregar();
    } catch (e) {
      M.toast(e.message);
    } finally {
      botao.disabled = false;
    }
  });

  corpo.addEventListener('click', async function (evento) {
    const alvo = evento.target.closest('[data-excluir]');
    if (!alvo) return;
    if (!confirm('Excluir esta receita?')) return;

    alvo.disabled = true;
    try {
      await M.api(URL_RECEITAS + alvo.dataset.excluir + '/', { method: 'DELETE' });
      M.toast('Receita excluída.', 'sucesso');
      await carregar();
    } catch (e) {
      alvo.disabled = false;
      M.toast(e.message);
    }
  });

  filtroCategoria.addEventListener('change', desenhar);
  filtroMes.addEventListener('change', desenhar);

  campoData.value = M.hojeISO();
  carregar();
});
