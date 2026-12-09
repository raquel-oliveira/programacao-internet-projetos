# Meu Bolso

Meu Bolso é uma aplicação web de controle financeiro mensal, desenvolvida para ajudar usuários a organizar despesas e receitas, classificá-las por categoria e acompanhar suas finanças.

O projeto está em desenvolvimento. O cadastro, o login, as páginas principais e as rotas da API para categorias, despesas e receitas já foram implementados.

## Objetivos

- Facilitar a organização das finanças pessoais.
- Permitir o registro de despesas e receitas por categoria.
- Separar lançamentos entre despesas e receitas.
- Acompanhar limites mensais por categoria.
- Apresentar resumos e relatórios financeiros.
- Disponibilizar acesso individual por meio de autenticação.

## Funcionalidades e estado atual

### Implementadas

- Cadastro de usuários com nome de usuário, e-mail e senha.
- Verificação da confirmação de senha.
- Verificação de nome de usuário já cadastrado.
- Login com autenticação do Django.
- Logout e encerramento da sessão do usuário.
- Proteção das páginas internas para usuários autenticados.
- Rotas e templates de Resumo, Gastos, Receitas, Categorias e Relatórios.
- Cadastro, consulta e exclusão de categorias.
- Cadastro de categorias do tipo despesa ou receita.
- Cadastro, consulta e exclusão de despesas.
- Cadastro, consulta e exclusão de receitas.
- Separação de lançamentos entre despesas e receitas.
- Associação de cada lançamento a uma categoria.
- Filtros por categoria, conforme implementado na interface.
- Acompanhamento de limites mensais por categoria.
- Resumo financeiro com totais de despesas e receitas.
- Relatórios financeiros integrados aos registros do usuário.
- API para categorias, despesas e receitas.
- Proteção das operações por autenticação, CSRF e restrição aos registros do usuário.

### Funcionalidades concluídas

As funcionalidades principais do projeto foram implementadas e integradas ao banco de dados.

O sistema permite cadastrar, consultar e excluir categorias, despesas e receitas. As melhorias futuras podem incluir edição completa dos registros, controle de status dos lançamentos, exportação de relatórios, gráficos mais detalhados, notificações de vencimento e publicação em produção.

## Pontos a verificar durante o desenvolvimento

- Aplicar as migrações após alterações nos modelos.
- Conferir se os arquivos JavaScript estão sendo carregados pelo Django.
- Conferir se as requisições `POST` e `DELETE` incluem o token CSRF.
- Conferir se cada usuário acessa apenas os próprios lançamentos e categorias.
- Conferir se despesas são gravadas com `tipo = "despesa"` e receitas com `tipo = "receita"`.
- Conferir se a tela de Gastos lista apenas categorias e lançamentos do tipo despesa.
- Conferir se a tela de Receitas lista apenas categorias e lançamentos do tipo receita.
- A existência de uma tela ou de um script não significa, por si só, que a funcionalidade esteja integrada ao banco de dados.

## Tecnologias utilizadas

- Python: linguagem utilizada no servidor.
- Django: framework web, autenticação e renderização de templates.
- HTML: estrutura das páginas.
- CSS: estilização das interfaces.
- JavaScript: interação com formulários, filtros e requisições à API.
- Fetch API: comunicação HTTP entre o navegador e o servidor.
- SQLite: banco de dados local, configurado em `setup/settings.py`.
- Git e GitHub: versionamento e hospedagem do repositório.
- Visual Studio Code: editor utilizado no desenvolvimento.
- Google Fonts: fontes Inter e Fraunces.

As versões das dependências devem ser conferidas no arquivo `requirements.txt`. Utilize uma versão de Python compatível com a versão de Django definida pelo projeto.

## Pré-requisitos

- Python instalado e disponível no terminal.
- pip disponível no ambiente Python.
- Git, caso o projeto seja obtido por clonagem.
- Navegador atualizado.
- Acesso à internet para instalar dependências e carregar fontes externas.

## Instalação e execução

### 1. Obter o projeto

Clone o repositório usando o endereço disponível no GitHub ou baixe e extraia o ZIP. Abra o terminal na pasta raiz do projeto, onde está o arquivo `manage.py`.

### 2. Criar o ambiente virtual

Windows:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
python3 -m venv .venv
```

### 3. Ativar o ambiente virtual

Windows — PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
```

Windows — Prompt de Comando:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Execute os próximos comandos com o ambiente virtual ativo.

### 4. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 5. Aplicar as migrações

Para instalar o projeto normalmente, aplique as migrações já fornecidas:

```bash
python manage.py migrate
```

Durante o desenvolvimento, após criar ou alterar modelos, gere e aplique as migrações correspondentes:

```bash
python manage.py makemigrations setorfinanceiro
python manage.py migrate
```

### 6. Iniciar o servidor local

```bash
python manage.py runserver
```

Acesse no navegador:

```text
http://127.0.0.1:8000/
```

Para encerrar o servidor, pressione `Ctrl + C` no terminal. O servidor acima é destinado ao desenvolvimento local, não à publicação em produção.

## Como utilizar

1. Acesse a página inicial.
2. Selecione a opção para criar uma conta.
3. Informe nome de usuário, e-mail, senha e confirmação de senha.
4. Após a confirmação do cadastro, acesse a tela de login.
5. Entre com nome de usuário e senha.
6. Navegue pelas páginas Resumo, Gastos, Receitas, Categorias e Relatórios.
7. Em **Categorias**, cadastre categorias do tipo despesa ou receita.
8. Em **Gastos**, cadastre despesas, consulte o histórico e exclua lançamentos.
9. Em **Receitas**, cadastre receitas, consulte o histórico e exclua lançamentos.

## Estrutura do projeto

```text
projeto_controle_financeiro/
├── manage.py
├── requirements.txt
├── README.md
├── setup/
│   ├── settings.py
│   └── urls.py
├── setorfinanceiro/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── templates/
│   └── setorfinanceiro/
│       ├── setor.html
│       ├── login.html
│       ├── cadastro.html
│       ├── cadastro_confirmacao.html
│       ├── resumo.html
│       ├── gastos.html
│       ├── receitas.html
│       ├── categorias.html
│       └── relatorios.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        ├── common.js
        ├── resumo.js
        ├── gastos.js
        ├── receitas.js
        ├── categorias.js
        └── relatorios.js
```

O `common.js` define o objeto `MeuBolso` e deve ser carregado antes dos scripts específicos de cada página, incluindo `gastos.js` e `receitas.js`. A pasta `static` precisa estar configurada entre os diretórios de arquivos estáticos do projeto.

## API implementada

A API está protegida por autenticação. As operações de alteração exigem o token CSRF do Django. Cada usuário só tem acesso aos próprios registros.

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | `/api/categorias/` | Listar categorias |
| POST | `/api/categorias/` | Cadastrar categoria |
| DELETE | `/api/categorias/<id>/` | Excluir categoria |
| GET | `/api/gastos/` | Listar despesas do usuário |
| POST | `/api/gastos/` | Cadastrar despesa |
| DELETE | `/api/gastos/<id>/` | Excluir despesa |
| GET | `/api/receitas/` | Listar receitas do usuário |
| POST | `/api/receitas/` | Cadastrar receita |
| DELETE | `/api/receitas/<id>/` | Excluir receita |

### Filtros

As rotas de categorias, despesas e receitas aceitam o parâmetro `tipo`:

```text
/api/categorias/?tipo=despesa
/api/categorias/?tipo=receita
/api/gastos/?tipo=despesa
/api/receitas/?tipo=receita
```

## Limitações e cuidados

- Atualize esta documentação conforme as funcionalidades forem concluídas e testadas.
- Nos arquivos apresentados, a tela de cadastro lista nomes e e-mails dos usuários. Remova essa exposição ou restrinja o acesso antes de uma publicação pública.
- Não publique senhas, chaves secretas, dados pessoais ou bancos com dados reais no repositório.
- A publicação em produção exige revisão das configurações de segurança e implantação.

## Equipe

- Otavio Augusto
- Antonio Phelippe
- Felipe Gabriel
