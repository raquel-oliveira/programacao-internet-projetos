/* =========================================================
   PLANIF - base.js
   Local sugerido no Django: static/js/base.js
   ========================================================= */

(function () {
  "use strict";

  var botaoMenu = document.getElementById("menuToggle");
  var sidebar = document.getElementById("sidebar");
  var overlay = document.getElementById("overlay");
  var larguraMobile = window.matchMedia("(max-width: 800px)");

  // ---------- Alternância entre temas ----------

  var botaoTema = document.getElementById("temaToggle");
  var temaTexto = document.getElementById("temaTexto");
  var temaIcone = document.getElementById("temaIcone");

  // Atualiza o texto e o ícone conforme o tema ativo
  function atualizarBotaoTema() {

    var temaAtual = document.documentElement.dataset.tema;

    if (temaAtual === "escuro") {

      temaTexto.textContent = "Modo claro";
      temaIcone.textContent = "☀️";

      botaoTema.setAttribute("aria-label", "Ativar modo claro");
      botaoTema.setAttribute("aria-pressed", "true");

    } else {

      temaTexto.textContent = "Modo escuro";
      temaIcone.textContent = "🌙";

      botaoTema.setAttribute("aria-label", "Ativar modo escuro");
      botaoTema.setAttribute("aria-pressed", "false");

    }
  }

  if (botaoTema && temaTexto && temaIcone) {

    // Atualiza o botão assim que a página carrega
    atualizarBotaoTema();

    botaoTema.addEventListener("click", function () {

      var temaAtual = document.documentElement.dataset.tema;

      var novoTema = temaAtual === "escuro" ? "claro" : "escuro";

      // Aplica o novo tema
      document.documentElement.dataset.tema = novoTema;

      // Atualiza o botão
      atualizarBotaoTema();

      // Recupera o token CSRF
      var csrfElemento = document.querySelector(
        '#csrfForm input[name="csrfmiddlewaretoken"]'
      );

      if (!csrfElemento) {
        console.error("Token CSRF não encontrado.");
        return;
      }

      var csrfToken = csrfElemento.value;

      // Envia a preferência para o Django
      fetch(botaoTema.dataset.url, {
        method: "POST",

        headers: {
          "Content-Type": "application/x-www-form-urlencoded",
          "X-CSRFToken": csrfToken
        },

        body: new URLSearchParams({
          tema: novoTema
        }),

        credentials: "same-origin"
      })

        .then(function (resposta) {
          if (!resposta.ok) {
            throw new Error("Não foi possível salvar o tema.");
          }

          return resposta.json();
        })

        .then(function (dados) {
          console.log("Tema salvo:", dados.tema);
        })

        .catch(function (erro) {
          console.error("Erro ao salvar o tema:", erro);
        });

    });

  }

  // ---------- Menu de três pontinhos dos calendários ----------
  var botoesMenuCalendario = document.querySelectorAll(".calendario-menu__btn");

  function fecharMenusCalendario(exceto) {
    botoesMenuCalendario.forEach(function (botao) {
      if (botao === exceto) return;
      botao.setAttribute("aria-expanded", "false");
      botao.nextElementSibling.hidden = true;
    });
  }

  botoesMenuCalendario.forEach(function (botao) {
    botao.addEventListener("click", function (evento) {
      evento.stopPropagation();
      var lista = botao.nextElementSibling;
      var abrir = lista.hidden;
      fecharMenusCalendario(botao);
      lista.hidden = !abrir;
      botao.setAttribute("aria-expanded", abrir ? "true" : "false");
    });
  });

  document.addEventListener("click", function () { fecharMenusCalendario(null); });
  document.addEventListener("keydown", function (evento) {
    if (evento.key === "Escape") fecharMenusCalendario(null);
  });

  // ---------- Foto de perfil ----------
  // ---------- Aba do perfil e troca de foto ----------
  var avatarBtn = document.getElementById("avatarBtn");
  var perfilAba = document.getElementById("perfilAba");

  var fecharPerfil = function () {
    if (!perfilAba) return;
    perfilAba.hidden = true;
    avatarBtn.setAttribute("aria-expanded", "false");
  };

  if (avatarBtn && perfilAba) {
    avatarBtn.addEventListener("click", function (evento) {
      evento.stopPropagation();
      var abrir = perfilAba.hidden;
      fecharFiltros();
      perfilAba.hidden = !abrir;
      avatarBtn.setAttribute("aria-expanded", abrir ? "true" : "false");
    });
    perfilAba.addEventListener("click", function (evento) {
      evento.stopPropagation();
    });
    document.addEventListener("click", fecharPerfil);
    document.addEventListener("keydown", function (evento) {
      if (evento.key === "Escape") fecharPerfil();
    });
  }

  var fotoModal = document.getElementById("fotoModal");
  var perfilFotoBtn = document.getElementById("perfilFotoBtn");

  if (perfilFotoBtn && fotoModal) {
    var fotoForm = document.getElementById("fotoForm");
    var fotoArquivo = document.getElementById("fotoArquivo");
    var fotoPrevia = document.getElementById("fotoPrevia");
    var fotoErro = document.getElementById("fotoErro");

    var mostrarErroFoto = function (mensagem) {
      fotoErro.textContent = mensagem;
      fotoErro.hidden = false;
    };

    var abrirFoto = function () {
      fecharPerfil();
      fotoModal.hidden = false;
      fotoArquivo.focus();
    };

    var fecharFoto = function () {
      fotoModal.hidden = true;
      fotoForm.reset();
      fotoPrevia.hidden = true;
      fotoErro.hidden = true;
      avatarBtn.focus();
    };

    perfilFotoBtn.addEventListener("click", abrirFoto);
    document.getElementById("fotoCancelar").addEventListener("click", fecharFoto);

    fotoModal.addEventListener("click", function (evento) {
      if (evento.target === fotoModal) fecharFoto();
    });

    document.addEventListener("keydown", function (evento) {
      if (evento.key === "Escape" && !fotoModal.hidden) fecharFoto();
    });

    fotoArquivo.addEventListener("change", function () {
      fotoErro.hidden = true;
      var arquivo = fotoArquivo.files[0];

      if (!arquivo) {
        fotoPrevia.hidden = true;
        return;
      }
      if (arquivo.size > 2 * 1024 * 1024) {
        mostrarErroFoto("A imagem deve ter no máximo 2 MB.");
        fotoArquivo.value = "";
        fotoPrevia.hidden = true;
        return;
      }
      fotoPrevia.src = URL.createObjectURL(arquivo);
      fotoPrevia.hidden = false;
    });

    fotoForm.addEventListener("submit", function (evento) {
      evento.preventDefault();

      var csrf = document.querySelector(
        '#csrfForm input[name="csrfmiddlewaretoken"]'
      ).value;

      fetch(fotoForm.action, {
        method: "POST",
        body: new FormData(fotoForm),
        headers: { "X-CSRFToken": csrf },
        credentials: "same-origin"
      })
        .then(function (resposta) {
          return resposta.json().then(function (dados) {
            return { ok: resposta.ok, dados: dados };
          });
        })
        .then(function (res) {
          if (!res.ok) {
            mostrarErroFoto(res.dados.erro || "Não foi possível enviar a foto.");
            return;
          }
          var url = res.dados.url + "?v=" + Date.now();
          ["avatarImg", "perfilImg"].forEach(function (id) {
            var img = document.getElementById(id);
            img.src = url;
            img.hidden = false;
          });
          ["avatarIcone", "perfilIcone"].forEach(function (id) {
            document.getElementById(id).hidden = true;
          });
          fecharFoto();
        })
        .catch(function () {
          mostrarErroFoto("Erro de conexão. Tente novamente.");
        });
    });
  }

  // ---------- Barra de pesquisa: painel de filtros ----------
  var botaoFiltros = document.getElementById("buscaFiltrosBtn");
  var painelFiltros = document.getElementById("buscaFiltros");

  var fecharFiltros = function () {
    if (!painelFiltros) return;
    painelFiltros.hidden = true;
    botaoFiltros.setAttribute("aria-expanded", "false");
  };

  if (botaoFiltros && painelFiltros) {
    botaoFiltros.addEventListener("click", function (evento) {
      evento.stopPropagation();
      var abrir = painelFiltros.hidden;
      painelFiltros.hidden = !abrir;
      botaoFiltros.setAttribute("aria-expanded", abrir ? "true" : "false");
    });
    painelFiltros.addEventListener("click", function (evento) {
      evento.stopPropagation();
    });
    document.addEventListener("click", fecharFiltros);
    document.addEventListener("keydown", function (evento) {
      if (evento.key === "Escape") fecharFiltros();
    });
  }

  if (!botaoMenu || !sidebar || !overlay) {
    return;
  }

  function abrirMenu() {
    sidebar.classList.add("is-open");
    overlay.hidden = false;
    document.body.classList.add("menu-aberto");
    botaoMenu.setAttribute("aria-expanded", "true");
    botaoMenu.setAttribute("aria-label", "Fechar menu lateral");
  }

  function fecharMenu() {
    sidebar.classList.remove("is-open");
    overlay.hidden = true;
    document.body.classList.remove("menu-aberto");
    botaoMenu.setAttribute("aria-expanded", "false");
    botaoMenu.setAttribute("aria-label", "Abrir menu lateral");
  }

  function alternarMenu() {
    if (sidebar.classList.contains("is-open")) {
      fecharMenu();
    } else {
      abrirMenu();
    }
  }

  // Botão hambúrguer
  botaoMenu.addEventListener("click", alternarMenu);

  // Clique no fundo escuro fecha o menu
  overlay.addEventListener("click", fecharMenu);

  // Tecla Esc fecha o menu
  document.addEventListener("keydown", function (evento) {
    if (evento.key === "Escape" && sidebar.classList.contains("is-open")) {
      fecharMenu();
      botaoMenu.focus();
    }
  });

  // Ao voltar para a tela grande, garante que o menu volte ao normal
  function aoMudarTamanho(evento) {
    if (!evento.matches) {
      fecharMenu();
    }
  }

  if (larguraMobile.addEventListener) {
    larguraMobile.addEventListener("change", aoMudarTamanho);
  } else {
    // Navegadores mais antigos
    larguraMobile.addListener(aoMudarTamanho);
  }
})();