# Meu Saldo: Inteligência financeira para a nova geração

Plataforma web **educativa** de organização financeira para jovens e adolescentes: registrar ganhos e gastos, definir limites e metas e aprender a lidar com dinheiro desde cedo, **sem realizar transações financeiras reais**.

> **Status do projeto: protótipo funcional em desenvolvimento.** Todas as funcionalidades principais (RF01 a RF12) já têm uma versão implementada e navegável. O vínculo parental ainda precisa de consentimento formal e revogação; detalhes estão na tabela de [Funcionalidades](#funcionalidades) e em [Limitações conhecidas](#limitações-conhecidas).

Projeto da disciplina de Projeto de Desenvolvimento de Software (PDS 2026) — IFRN, Campus São Gonçalo do Amarante.

---

## Sumário

1. [Descrição](#descrição)
2. [Objetivos](#objetivos)
3. [Funcionalidades](#funcionalidades)
4. [Tecnologias utilizadas](#tecnologias-utilizadas)
5. [Pré-requisitos](#pré-requisitos)
6. [Instalação e execução](#instalação-e-execução)
7. [Testes automatizados](#testes-automatizados)
8. [Rotas disponíveis](#rotas-disponíveis)
9. [Estrutura do projeto](#estrutura-do-projeto)
10. [Problemas comuns](#problemas-comuns)
11. [Limitações conhecidas](#limitações-conhecidas)
12. [Próximos passos](#próximos-passos)
13. [Equipe](#equipe)

---

## Descrição

Muitos jovens começam a usar crédito sem preparo e sem educação financeira, o que muitas vezes leva ao endividamento e à perda do controle do orçamento. Aplicativos como Mobills e Organizze são referência em controle financeiro, mas miram o público adulto e não têm uma abordagem educativa nem uma linguagem pensada para os mais jovens.

O **Meu Saldo** propõe uma ferramenta prática, acessível e educativa para acompanhar ganhos e gastos de perto, incentivando o consumo consciente. A interface usa pequenos "empurrões" digitais (Teoria do Nudge, de Thaler e Sunstein): alertas preventivos e metas visuais que orientam o jovem sem limitar sua autonomia.

**Fora do escopo:** consultoria financeira personalizada, transferência de valores e integração com contas bancárias.

## Objetivos

**Objetivo geral:** desenvolver uma plataforma web educativa voltada à organização financeira de jovens.

**Objetivos específicos:**

- Permitir o registro de receitas e despesas;
- Classificar os gastos por categorias;
- Exibir dashboards com gráficos e resumos financeiros;
- Implementar alertas quando limites forem atingidos;
- Desenvolver simulador de juros simples e compostos;
- Oferecer conteúdos educativos sobre finanças pessoais;
- Criar e acompanhar metas financeiras;
- Garantir a segurança e a privacidade dos dados dos usuários (LGPD, com atenção ao Art. 14 sobre dados de adolescentes).

## Funcionalidades

Os códigos (RF) são os requisitos funcionais da documentação do projeto.

| Código | Funcionalidade | Situação |
|---|---|---|
| RF01 | Cadastro de usuário: nome, e-mail, **data de nascimento**, e-mail do responsável (obrigatório para menores de 18 anos), senha e confirmação, com validação de senha e e-mail único | ✅ Disponível |
| RF02 | Login com e-mail e senha, "manter sessão ativa", logout, **redefinição de senha por e-mail** e **bloqueio após 5 tentativas inválidas** | ✅ Disponível — *em desenvolvimento o e-mail de redefinição aparece no terminal; o bloqueio dura 15 minutos e vale por combinação de IP e e-mail* |
| RF03 | Registro de receitas (criar, editar, excluir) | ✅ Disponível |
| RF04 | Registro de despesas (criar, editar, excluir) | ✅ Disponível |
| RF05 | Categorização de receitas e despesas | ✅ Disponível — 12 categorias padrão e categorias próprias por usuário, com tipo e ícone |
| RF06 | Dashboard com gráficos e resumos financeiros | ✅ Disponível — saldo, entradas, saídas, gastos do mês, movimentações recentes, metas, **gráfico de linha com a evolução mensal de receitas e despesas** e gráfico de rosca das despesas por categoria |
| RF07 | Definição de limites de gastos por categoria | ✅ Disponível — limite mensal recorrente por categoria de despesa |
| RF08 | Alertas de limite atingido (aviso aos 80% e aos 100%) | ✅ Disponível — aviso na hora do registro, painel no dashboard e **histórico gravado** na tela Alertas (com contador de não lidos no menu) |
| RF09 | Simulador de juros simples e compostos | ✅ Disponível — inclui projeção de poupança (juros compostos com aporte por período) |
| RF10 | Conteúdos educativos sobre finanças | ✅ Disponível — 6 conteúdos (organização, necessidades x desejos, metas, juros, orçamento e consumo consciente), cada um com uma dica |
| RF11 | Metas financeiras com barra de progresso | ✅ Disponível — criar, **editar**, **excluir** e atualizar o progresso; prazo futuro obrigatório |
| RF12 | Vínculo entre adolescente e responsável legal | ✅ Disponível — convite por e-mail (SMTP configurável ou terminal em desenvolvimento), confirmação explícita por formulário, revogação por qualquer conta vinculada e painel; **a conta do menor só é liberada após a confirmação (RN02)**; |

**Telas extras:** **Alertas** (`/alertas/`, histórico), **Configurações** (`/usuarios/configuracoes/`, alterar nome e senha) e **Segurança e LGPD** (`/privacidade/`), que explica as práticas adotadas e o que falta para a conformidade com a LGPD.

### Como as principais funcionalidades funcionam

- **Movimentações:** cada registro tem tipo (receita ou despesa), descrição, valor maior que zero, categoria e data. A categoria precisa ser compatível com o tipo escolhido. A lista pode ser filtrada por receitas ou despesas, e os botões **Nova receita** e **Nova despesa** abrem o formulário já com o tipo escolhido.
- **Limites e alertas:** o limite é mensal e recorrente, por categoria de despesa. Ao registrar ou editar uma despesa (ou salvar um limite), o sistema confere o uso do mês: aos 80% grava um alerta preventivo e aos 100% um alerta de limite atingido, cada um uma única vez por categoria e mês. O aviso aparece na hora, no dashboard e no histórico da tela **Alertas**. As cores seguem tons pastéis de laranja, sem vermelho, para orientar sem punir.
- **Metas:** podem ser editadas e excluídas. O progresso é atualizado manualmente pelo botão "Atualizar progresso" e a meta é marcada como concluída ao atingir o valor alvo (também se o alvo for reduzido até o valor já guardado).
- **Simulador:** calcula o montante final, os juros e mostra a fórmula usada (simples: `M = C × (1 + i × t)`; compostos: `M = C × (1 + i)^t`; poupança: compostos com aporte no fim de cada período, `M = C × (1 + i)^t + A × ((1 + i)^t − 1) ÷ i`). Todos os valores são fictícios.
- **Vínculo com responsável (RN02):** ao se cadastrar como menor de 18 anos, o convite ao responsável é criado e enviado (SMTP, ou terminal no desenvolvimento), e o status do **Acordo parental** aparece como *Pendente*. Enquanto o responsável não confirmar, o menor só acessa o painel Responsável, o simulador, os conteúdos educativos e a página de privacidade; dashboard, movimentações, metas, limites e alertas ficam bloqueados. O responsável precisa ter uma conta com **o mesmo e-mail do convite** e confirmar por formulário; abrir o link não confirma o vínculo. Depois da confirmação, a conta do jovem é liberada e o responsável vê o saldo e as 5 últimas movimentações dele. O item **Responsável** do menu só aparece para menores e para quem é (ou foi convidado como) responsável.

### Requisitos não funcionais atendidos (parcial)

- Senhas armazenadas com criptografia (hash do Django);
- Proteção CSRF nos formulários;
- Cada usuário só acessa os próprios dados (movimentações, metas e limites filtrados pelo usuário autenticado);
- Redirecionamento após o login protegido contra endereços externos;
- Layout responsivo com CSS próprio, com menu lateral que vira menu hambúrguer (☰) em telas pequenas (RNF01 e RNF02).

A conformidade total com a LGPD (RNF04) ainda depende de política de privacidade formal, consentimento, retenção e exclusão de dados e de tratamento mais completo dos dados de menores.

**Regras de negócio previstas:** o sistema não realiza movimentações reais (RN01); menores de idade terão responsável vinculado (RN02); os alertas seguem os limites definidos pelo usuário (RN03); o sistema é educativo e não substitui consultoria financeira (RN04).

### Código-base herdado

O repositório foi iniciado a partir de um projeto didático de **gerenciador de tarefas** em Django. Esse código (app `tarefas`: tarefas, categorias de tarefas e lista com busca) **continua no repositório**, agora sob o prefixo `/tarefas/`, mas **não faz parte das funcionalidades do Meu Saldo**. Suas telas usam um layout próprio (`templates/tarefas/base_tarefas.html`, com Bootstrap), separado do layout do Meu Saldo, e têm um botão para voltar ao Meu Saldo. O app será removido ou adaptado conforme o desenvolvimento avançar.

## Tecnologias utilizadas

### Em uso hoje

| Tecnologia | Uso |
|---|---|
| [Python](https://www.python.org/) 3.12 ou superior | Linguagem do back-end |
| [Django](https://www.djangoproject.com/) 6.1 | Framework web (autenticação, formulários, templates, admin) |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Leitura das variáveis do arquivo `.env` |
| SQLite | Banco de dados (já incluso no Python) |
| HTML + Django Templates | Páginas |
| CSS próprio (`meusaldo.css`) | Layout responsivo e identidade visual do Meu Saldo (menu lateral, cards, barras de progresso) |
| [Google Fonts](https://fonts.google.com/) (DM Sans e Manrope, via CDN) | Tipografia |
| [Chart.js](https://www.chartjs.org/) (via CDN) | Gráfico de rosca do dashboard |
| JavaScript | Pequenas interações (ex.: copiar código do convite) |
| Git e GitHub | Controle de versão |

As dependências Python estão em [`requirements.txt`](requirements.txt).

> O Bootstrap **não é carregado** pelas telas do Meu Saldo. Ele é usado somente pelo layout do código-base de tarefas (`/tarefas/`).

### Previstas na documentação

A documentação de planejamento descreve uma arquitetura cliente-servidor com front-end em HTML5, CSS3 (Tailwind) e JavaScript (React), back-end em Node.js com Express, API REST e banco de dados relacional. **Essa arquitetura ainda não foi adotada no código atual**, que usa Django conforme a tabela acima.

## Pré-requisitos

- **Python 3.12 ou superior** (confira com `python --version`; no Linux/Mac pode ser `python3 --version`).
- **pip** (vem junto com o Python).
- **Git**, para clonar o repositório.
- **Internet** ao abrir o sistema: fontes e o gráfico do dashboard são carregados por CDN. Sem internet o sistema funciona, mas sem as fontes e sem o gráfico.

## Instalação e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/galaxydoido/Meu-Saldo.git
cd Meu-Saldo
```

### 2. Criar e ativar o ambiente virtual

**Windows (PowerShell ou CMD):**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Quando ativo, o terminal mostra `(.venv)` no início da linha.

> No PowerShell, se aparecer erro de "execução de scripts desabilitada", rode uma vez:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e ative de novo.

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o arquivo `.env` (obrigatório)

O projeto **não inicia sem a variável `SECRET_KEY`**. O arquivo `.env` não vem no repositório (é secreto), então crie o seu a partir do modelo `.env.example`, que fica na **raiz do projeto**, ao lado do `manage.py`:

**Windows:**

```bash
copy .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Gere uma chave própria para desenvolvimento:

```bash
python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"
```

e cole o resultado em `SECRET_KEY=` dentro do `.env`.

| Variável | Obrigatória | Descrição |
|---|---|---|
| `SECRET_KEY` | Sim | Chave secreta do Django. Gere uma chave própria; não reutilize chaves publicadas. |
| `DEBUG` | Não | `True` (padrão) para desenvolvimento; `False` em produção. |
| `ALLOWED_HOSTS` | Não | Hosts separados por vírgula; inclua o domínio do deploy em produção. |
| `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `DEFAULT_FROM_EMAIL` | Não | Configuração SMTP. Sem `EMAIL_HOST`, mensagens são exibidas no terminal do servidor. |

### 5. Criar o banco de dados

```bash
python manage.py migrate
```

Cria o arquivo `db.sqlite3` e as tabelas (usuários, perfis, tarefas e as tabelas financeiras, incluindo a de alertas). Se você já tinha um `db.sqlite3` de uma versão anterior, rode o mesmo comando para aplicar a migração nova (`financeira/0002_alerta`).

### 6. (Opcional) Criar um administrador

```bash
python manage.py createsuperuser
```

Necessário apenas para entrar em `/admin/`.

### 7. Iniciar o servidor

```bash
python manage.py runserver
```

Abra no navegador: **http://127.0.0.1:8000/**

### 8. Primeiro uso

1. Você será levado à tela de login. Clique em **Criar cadastro** e informe nome, e-mail, data de nascimento e senha (pelo menos 8 caracteres, não pode ser só números nem muito comum). **Se tiver menos de 18 anos, o e-mail do responsável é obrigatório e a conta só é liberada depois que ele confirmar o vínculo.**
2. Entre com o **e-mail** e a senha cadastrados. Se não marcar "Manter sessão ativa", a sessão termina ao fechar o navegador.
3. Você cai no **dashboard** (`/`). Pelo menu lateral, acesse **Movimentações**, **Minhas metas**, **Limites**, **Alertas**, **Simulador**, **Aprenda**, **Responsável** (quando aplicável), **Segurança e LGPD** e **Configurações**.
4. Comece pelo botão **＋ Nova movimentação** para registrar uma receita ou despesa. Depois defina um limite em **Limites** e veja o alerta aparecer no dashboard quando os gastos chegarem a 80% do valor.

**Esqueceu a senha?** Na tela de login, clique em **Esqueci minha senha**. Com SMTP configurado no `.env`, a mensagem é enviada por e-mail; sem SMTP, o **link aparece no terminal** onde o servidor está rodando.

Para parar o servidor, use `Ctrl + C` no terminal.

## Testes automatizados

```bash
python manage.py test
```

São 79 testes, todos passando:

- **`usuarios`:** cadastro (senha fraca, senhas diferentes, e-mail duplicado, senha criptografada, data de nascimento obrigatória, menor de idade com e sem responsável), login e logout, bloqueio de redirecionamento externo, bloqueio após 5 tentativas, redefinição de senha por e-mail e configurações da conta (nome e senha);
- **`financeira`:** acesso apenas com login; movimentações; isolamento de dados entre usuários; saldo e totais; gráfico de evolução; limites e alertas (aviso aos 80% e 100%, gravação sem repetição e histórico); metas (criar, editar, excluir, concluir); simulador (simples, compostos e poupança); vínculo parental e bloqueio da conta de menores até a confirmação (RN02);
- **`tarefas`:** código-base herdado.

## Rotas disponíveis

Todas as rotas abaixo exigem login, exceto as de `/usuarios/`.

### Meu Saldo

| URL | Descrição |
|---|---|
| `/` | Dashboard (visão geral) |
| `/movimentacoes/` | Histórico de receitas e despesas (filtro: `?tipo=R` ou `?tipo=D`) |
| `/movimentacoes/nova/` | Registrar movimentação |
| `/movimentacoes/<id>/editar/` | Editar movimentação |
| `/movimentacoes/<id>/excluir/` | Excluir movimentação (somente POST) |
| `/metas/` | Criar e listar metas |
| `/metas/<id>/contribuir/` | Atualizar progresso da meta (somente POST) |
| `/metas/<id>/editar/` | Editar meta |
| `/metas/<id>/excluir/` | Excluir meta (somente POST) |
| `/limites/` | Definir limites e acompanhar o uso |
| `/categorias/` | Criar, editar e excluir categorias próprias |
| `/alertas/` | Histórico de alertas de limite (POST marca todos como lidos) |
| `/simulador/` | Simulador de juros simples e compostos |
| `/educativo/` | Conteúdos educativos |
| `/movimentacoes/nova/?tipo=R` ou `?tipo=D` | Atalho para nova receita ou nova despesa |
| `/responsavel/` | Acordo parental, convites e vínculo com responsável legal |
| `/responsavel/aceitar/<código>/` | Confirmação do vínculo pelo responsável |
| `/responsavel/<id>/revogar/` | Encerrar um vínculo (somente POST) |
| `/privacidade/` | Segurança e privacidade |

### Usuários

| URL | Descrição |
|---|---|
| `/usuarios/login/` | Login |
| `/usuarios/cadastro/` | Criar conta |
| `/usuarios/configuracoes/` | Alterar nome e senha (exige login) |
| `/usuarios/logout/` | Sair (somente POST) |
| `/usuarios/senha/redefinir/` | Pedir redefinição de senha |
| `/usuarios/senha/enviado/` | Confirmação de pedido enviado |
| `/usuarios/senha/confirmar/<uid>/<token>/` | Definir a nova senha (link recebido por e-mail) |
| `/usuarios/senha/concluida/` | Confirmação de senha alterada |

### Outras

| URL | Descrição |
|---|---|
| `/admin/` | Administração do Django (superusuário) |
| `/tarefas/` e demais (`nova/`, `<id>/editar/`, `categorias/`...) | Código-base de tarefas (não faz parte do Meu Saldo) |

## Estrutura do projeto

```text
.
├── manage.py              # Comandos do Django (runserver, migrate, test...)
├── requirements.txt       # Dependências Python
├── .env.example           # Modelo das variáveis de ambiente (copie para .env)
├── setup/                 # Configuração do projeto (settings.py, urls.py, wsgi/asgi)
├── usuarios/              # Cadastro, login, logout, redefinição de senha e perfil (RF01 e RF02)
├── financeira/            # Núcleo do Meu Saldo: movimentações, categorias, metas, limites, alertas,
│                          #   simulador, conteúdos educativos e vínculo parental (RF03 a RF12);
│                          #   servicos.py concentra as regras de alertas e de conta de menor (RN02)
├── tarefas/               # Código-base herdado (gerenciador de tarefas)
├── templates/             # Páginas HTML (base.html, usuarios/, financeira/, tarefas/)
└── static/                # CSS (meusaldo.css), JavaScript e imagens
```

### Modelos de dados

| Modelo | App | Para que serve |
|---|---|---|
| `Perfil` | `usuarios` | Data de nascimento e e-mail do responsável do usuário |
| `CategoriaFinanceira` | `financeira` | Categoria de receita, despesa ou ambos, com ícone. As padrão são criadas automaticamente |
| `Transacao` | `financeira` | Receita ou despesa (valor, descrição, categoria e data) |
| `LimiteCategoria` | `financeira` | Limite de gasto por categoria |
| `MetaFinanceira` | `financeira` | Meta com valor alvo, valor atual e prazo; calcula o percentual de progresso |
| `VinculoResponsavel` | `financeira` | Convite e vínculo entre jovem e responsável, com código único e confirmação |
| `Alerta` | `financeira` | Alerta de 80% ou 100% do limite, gravado uma vez por categoria e mês, com indicação de lido |

## Problemas comuns

| Mensagem / sintoma | Causa e solução |
|---|---|
| `ImproperlyConfigured: Defina SECRET_KEY no arquivo .env` | O `.env` não existe ou está fora da raiz. Refaça o passo 4. |
| `ModuleNotFoundError: No module named 'django'` (ou `dotenv`) | Ambiente virtual inativo ou dependências não instaladas. Refaça os passos 2 e 3. |
| `No matching distribution found for Django==6.1` | Python antigo. Instale o Python 3.12 ou superior. |
| `'python' não é reconhecido` / `command not found` | Tente `py` (Windows) ou `python3` (Linux/Mac). |
| Fontes diferentes ou gráficos do dashboard ausentes | Sem internet (fontes e Chart.js vêm de CDN). |
| Os gráficos não aparecem mesmo com internet | O de linha só aparece quando há movimentações no ano e o de rosca quando há despesas no mês atual. |
| Conta de menor de idade redirecionada para a tela Responsável | Esperado (RN02): o responsável precisa confirmar o vínculo antes de a conta ser liberada. |
| `Muitas tentativas inválidas. Tente novamente em 15 minutos.` | Foram 5 logins inválidos seguidos para o mesmo e-mail a partir do mesmo IP. Aguarde 15 minutos, ou reinicie o servidor em desenvolvimento. |
| Não chegou o e-mail de redefinição de senha | Em desenvolvimento o e-mail é impresso **no terminal do servidor**, não enviado. Procure o link lá. |
| `Error: That port is already in use` | Rode em outra porta: `python manage.py runserver 8080`. |

## Limitações conhecidas

- **Bloqueio de login:** o contador fica no cache em memória do Django, então é zerado quando o servidor reinicia e não é compartilhado entre vários processos. Para produção, será preciso configurar um cache compartilhado (por exemplo, Redis).
- **E-mail:** SMTP é opcional e configurado por variáveis no `.env`. Sem SMTP, redefinição e convite aparecem no terminal do servidor; compartilhe o código do convite manualmente.
- **Notificações:** os alertas são gerados quando o usuário registra ou edita uma despesa ou salva um limite, e ficam gravados para consulta. Não há notificação push nem e-mail (previstos como trabalho futuro).
- **Categorias:** categorias com movimentações não podem ser excluídas; primeiro altere ou exclua essas movimentações.
- **Limites:** apenas limite mensal recorrente (os campos de mês e ano específicos existem no modelo, mas ainda não têm tela).
- **Metas:** o progresso é lançado manualmente e não está ligado às movimentações.
- **Dashboard:** os totais de entradas, saídas e saldo são acumulados (todo o histórico).
- **Vínculo parental:** confirmação e revogação exigem ação explícita por formulário (POST); ainda não há registro formal de consentimento.
- **Conta:** a exclusão pela tela Configurações remove a conta e os dados associados; a remoção de dados do servidor depende das práticas de hospedagem e dos backups.
- **LGPD:** a tela de privacidade informa as práticas atuais, mas o projeto não passou por uma auditoria de conformidade.
- **Arquitetura x documentação:** a documentação de planejamento prevê React, Tailwind, Node.js/Express e API REST; o projeto foi implementado em Django com páginas renderizadas no servidor. O arquivo `Ajustes_para_a_documentacao.md` traz o texto sugerido para alinhar as seções 5.4, 6.1 e 7 do documento.
- **Código herdado:** o app `tarefas` ainda está no projeto, e `style.css` e `script.js` em `static/` são usados somente por ele.

## Próximos passos

**Pendências das funcionalidades atuais:**

- Configurar credenciais SMTP para envio de e-mail em produção;
- Cache compartilhado para o bloqueio de login em produção;
- Fluxo parental mais completo: consentimento registrado (RF12, RNF04);
- Remover ou migrar o código-base de tarefas e seus arquivos estáticos.

**Trabalhos futuros previstos na documentação:**

- **Gamificação:** missões, conquistas e medalhas virtuais para incentivar o cumprimento das metas;
- **Quizzes** ao final de cada conteúdo educativo, com pontuação fictícia;
- **Aplicativo nativo** (Android e iOS), com notificações push em tempo real para os alertas de gastos.

## Equipe

| Integrante | Papel |
|---|---|
| Kellyane Pereira da Silva | Desenvolvimento |
| João Ricardo Dantas Mendes | Desenvolvimento |

**Disciplina:** Projeto de Desenvolvimento de Software — **Professoras:** Camila Taumaturgo, Raquel Lopes
