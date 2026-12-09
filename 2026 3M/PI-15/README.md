
# Tarefinhas IF

## Sobre o projeto

O Tarefinhas IF é um sistema web de gerenciamento de tarefas
e clientes, desenvolvido como projeto da disciplina de
Programação para Internet do IFRN.

O objetivo do sistema é facilitar a organização de tarefas,
clientes, categorias, prazos e prioridades.

## Funcionalidades

- Cadastro, edição, listagem e exclusão de tarefas.
- Cadastro, edição, listagem e exclusão de clientes.
- Cadastro, edição, listagem e exclusão de categorias.
- Definição de prioridades e prazos.
- Controle do status das tarefas.
- Pesquisa de tarefas pelo título.
- Filtros por prioridade, status e categoria.
- Login e logout de usuários.
- Cadastro de novos usuários.
- Controle de acesso às páginas.
- Painel administrativo.
- Separação de tarefas, clientes e categorias por usuário.
- Proteção contra acesso aos registros de outras contas.
- Validação de categorias duplicadas por usuário.
- Mensagens de erro nos formulários.
- Proteção contra exclusão de clientes e categorias vinculados a tarefas.

## Tecnologias utilizadas

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite
- Git e GitHub

## Pré-requisitos

- Python instalado.
- Git instalado.
- Terminal ou PowerShell.

## Instalação e execução

Clone o repositório:

```bash
git clone https://github.com/dev0001gui/Gerenciamento-de-tarefas-e-clientes.git
```

Entre na pasta do projeto:

```bash
cd Gerenciamento-de-tarefas-e-clientes
```

Crie o ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute as migrações:

```bash
python manage.py migrate
```

Opcionalmente, crie um usuário administrador para acessar
o painel administrativo do Django:

```bash
python manage.py createsuperuser
```

Inicie o servidor:

```bash
python manage.py runserver
```

Acesse o sistema pelo navegador:

http://127.0.0.1:8000/

Caso não possua uma conta, clique em "Cadastre-se"
na página de login.

## Banco de dados

O sistema utiliza SQLite e possui três modelos principais:

- Tarefa
- Cliente
- Categoria

As tarefas possuem uma categoria obrigatória e podem
estar relacionadas a um cliente.

Os novos registros são associados ao usuário responsável
pelo seu cadastro.

## Controle de acesso

O sistema exige autenticação para acessar suas funcionalidades
de gerenciamento.

Cada usuário possui suas próprias tarefas, clientes e categorias,
não podendo visualizar, editar ou excluir registros de outras
contas pelas páginas comuns do sistema.

Novos usuários podem criar uma conta pela página de cadastro.

O sistema também impede o acesso direto aos registros de outros
usuários por meio de URLs.

Os administradores possuem acesso ao painel administrativo
do Django conforme suas permissões.

## Testes realizados

- Cadastro de usuários.
- Login e logout.
- Validação de informações nos formulários.
- Cadastro, edição, listagem e exclusão de registros.
- Pesquisa e filtragem de tarefas.
- Separação de registros entre duas contas.
- Validação de categorias duplicadas.
- Bloqueio de acesso indevido aos registros de outra conta.
- Verificação das migrações e configurações do Django.

Os testes de funcionamento foram realizados manualmente.

## Integrantes

- Guilherme Paulo de Macedo
- Renato Costa
- Igor Luis

## Informações acadêmicas

Instituição: IFRN - Campus São Gonçalo do Amarante

Turma: INFO 3M

Disciplina: Programação para Internet

Projeto: PI-15 - Gerenciamento de Tarefas e Clientes
