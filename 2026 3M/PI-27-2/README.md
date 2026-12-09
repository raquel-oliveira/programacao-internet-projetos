# NUARTE — Controle de Materiais

Sistema web desenvolvido para auxiliar no controle de empréstimos e devoluções de instrumentos e materiais do Núcleo de Arte do IFRN — Campus São Gonçalo do Amarante.

## Funcionalidades

- Cadastro de empréstimos;
- Registro de devoluções;
- Identificação dos estudantes e bolsistas pela matrícula;
- Registro do estado de conservação dos materiais na devolução;
- Consulta ao histórico de empréstimos;
- Painel administrativo.

## Tecnologias utilizadas

- Python
- Django
- SQLite
- HTML
- CSS

## Como executar o projeto

Crie o ambiente virtual:

```powershell
python -m venv venv
```

Ative o ambiente virtual:

```powershell
.\venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
pip install -r requirements.txt
```

Realize as migrações:

```powershell
python manage.py migrate
```

Crie um usuário administrador:

```powershell
python manage.py createsuperuser
```

Inicie o servidor:

```powershell
python manage.py runserver
```

Acesse o sistema em http://127.0.0.1:8000/

## Sobre o projeto

O sistema foi desenvolvido como parte do Projeto Integrador, com o objetivo de facilitar a organização e o acompanhamento dos materiais do NUARTE.