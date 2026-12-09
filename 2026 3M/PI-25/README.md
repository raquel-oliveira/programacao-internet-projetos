# 1. Título do projeto

**Planejamento Integrado do IF (PLANIF)**

---

# 2. Descrição

O **PLANIF** é um sistema web de gerenciamento de agenda desenvolvido para auxiliar na organização de compromissos, eventos e tarefas de alunos e professores do IFRN – Campus São Gonçalo do Amarante.

**Problema que busca resolver:** muitos estudantes e professores ainda organizam sua rotina com agendas físicas, anotações dispersas ou aplicativos genéricos, que não atendem ao contexto escolar. Isso contribui para o esquecimento de prazos, o acúmulo de tarefas e a dificuldade de planejar a rotina acadêmica.

**Propósito:** centralizar as atividades dos usuários em um único ambiente, permitindo acompanhar compromissos de forma prática e organizada, com mais produtividade e controle das atividades diárias.

> Projeto desenvolvido para o componente curricular *Projeto de Desenvolvimento de Software* do Curso Técnico em Informática do IFRN – Campus São Gonçalo do Amarante, sob orientação da professora Camila Taumaturgo.

---

# 3. Objetivos

- Facilitar a organização de compromissos e atividades.
- Permitir o gerenciamento de eventos e tarefas.
- Proporcionar uma visualização organizada dos compromissos.
- Auxiliar no planejamento da rotina dos usuários.
- Disponibilizar notificações para acompanhamento das atividades.

---

# 4. Funcionalidades

O PLANIF está organizado em três módulos principais: usuários, agenda e notificações. A tabela apresenta o estado das funcionalidades conforme a implementação atual do projeto.

**Legenda:** Implementada | Parcialmente implementada | Não implementada

### 4.1 Módulo de Usuário

| Código | Funcionalidade | Descrição | Status |
|--------|----------------|-----------|--------|
| RF01 | Cadastrar usuário | Permite o cadastro de usuários com nome, e-mail, senha e tipo de usuário (aluno ou professor). | Implementada |
| RF02 | Fazer login | Permite a autenticação por e-mail e senha. | Implementada |
| RF03 | Recuperar senha | Permite solicitar a redefinição de senha por meio do fluxo de recuperação do Django. Na configuração atual, a mensagem e o link são exibidos no terminal, sem envio real por e-mail. | Parcialmente implementada |

### 4.2 Módulo de Eventos e Tarefas

| Código | Funcionalidade | Descrição | Status |
|--------|----------------|-----------|--------|
| RF04 | Gerenciar eventos e tarefas | Permite criar, editar e excluir eventos e tarefas, com informações como título, descrição, data, horário e prioridade. | Implementada |
| RF05 | Organizar tarefas | Permite organizar os compromissos por calendário, data, tipo e prioridade. | Parcialmente implementada |
| RF06 | Marcar tarefas como concluídas | Permite concluir e reabrir tarefas, registrando a data de conclusão. | Implementada |
| RF07 | Visualizar agenda | Apresenta a agenda em visualizações mensal, semanal e diária. | Implementada |

### 4.3 Módulo de Pesquisa e Notificação

| Código | Funcionalidade | Descrição | Status |
|--------|----------------|-----------|--------|
| RF08 | Pesquisar eventos | Permite pesquisar compromissos pelo título ou descrição e filtrar por período e tipo (evento ou tarefa). | Implementada |
| RF09 | Exibir resumo diário de compromissos | A agenda apresenta os compromissos cadastrados no calendário ativo, organizados visualmente. | Parcialmente implementada |
| RF10 | Enviar notificação | Gera lembretes para eventos e tarefas e executa a verificação dos lembretes pendentes por meio de um comando de gerenciamento. | Parcialmente implementada |
| RF11 | Personalizar notificações | Permite definir, no cadastro de cada compromisso, se haverá lembrete e com quanto tempo de antecedência. | Implementada |

Além dessas funcionalidades, o sistema possui gerenciamento de calendários, alteração de tema visual, foto de perfil e uma área para consultar e marcar notificações como lidas.

---

# 5. Tecnologias utilizadas

O desenvolvimento do PLANIF utiliza tecnologias voltadas à construção de aplicações web, organização de dados e desenvolvimento de interfaces.

### Linguagens, framework e banco de dados

- **HTML:** estruturação das páginas.
- **CSS:** estilização e responsividade das interfaces.
- **JavaScript:** implementação de interatividade nas telas.
- **Python:** processamento das informações e implementação das regras de negócio.
- **Django:** framework web utilizado no back-end.
- **SQLite:** banco de dados utilizado na configuração atual do projeto.

### Ferramentas

- **Visual Studio Code (VS Code):** ambiente de desenvolvimento.
- **Figma:** prototipação das interfaces.
- **Lucidchart:** elaboração dos diagramas do sistema.
- **Canva:** criação de materiais gráficos.
- **Git e GitHub:** controle de versão e hospedagem do repositório.

### Metodologia e modelagem

- **Scrum:** metodologia ágil adotada para organização das atividades.
- **UML:** linguagem utilizada para representação e modelagem do sistema.

---

# 6. Pré-requisitos

**Configuração utilizada no desenvolvimento:**

| Software / Tecnologia | Versão / configuração | Finalidade |
|-----------------------|------------------------|------------|
| Windows | 10 ou 11 (64 bits) | Sistema operacional recomendado |
| Python | 3.13 | Linguagem do back-end |
| Django | 6.1.1 | Framework web |
| pip | Versão compatível/atual | Instalação de dependências Python |
| SQLite | Versão incluída/suportada pelo Python | Banco de dados |
| Visual Studio Code | Versão estável atual | Ambiente de desenvolvimento |
| Navegador | Versão atual | Acesso à aplicação |

As dependências Python estão listadas no arquivo `requirements.txt`. HTML, CSS e JavaScript são interpretados pelo navegador e não precisam ser instalados separadamente. O projeto utiliza JavaScript puro, sem necessidade de Node.js.

**Recomenda-se também:**

- Extensão **Python**, da Microsoft, no VS Code.
- Extensão **Pylance**, para suporte e análise de código Python.
- Ambiente virtual Python (**venv**), para isolamento das dependências.
- Git, para clonar e atualizar o repositório.

---

# 7. Instalação e execução

As etapas abaixo descrevem a preparação do projeto em uma máquina Windows. Os comandos podem ser adaptados para outros sistemas operacionais.

### 7.1 Instalar os programas necessários

- **Python:** [https://www.python.org/downloads/](https://www.python.org/downloads/)
- **Visual Studio Code:** [https://code.visualstudio.com/](https://code.visualstudio.com/)
- **Git:** [https://git-scm.com/downloads](https://git-scm.com/downloads)
- **Navegador:** Google Chrome, Microsoft Edge ou Firefox.

> Durante a instalação do Python no Windows, marque a opção **Add Python to PATH**.

### 7.2 Verificar as instalações

Abra o terminal do Windows ou do VS Code e execute:

```bash
python --version
git --version
pip --version
```

### 7.3 Clonar o repositório

Substitua `URL_DO_REPOSITORIO` pelo endereço do repositório do PLANIF no GitHub:

```bash
git clone URL_DO_REPOSITORIO
cd Projeto_PLANIF
```

O nome da pasta criada pelo Git pode variar conforme o nome do repositório. Entre na pasta que contém o arquivo `manage.py`.

### 7.4 Abrir o projeto no Visual Studio Code

Dentro da pasta do projeto, execute:

```bash
code .
```

Também é possível abrir o VS Code manualmente e selecionar **File → Open Folder**, escolhendo a pasta do PLANIF.

### 7.5 Criar e ativar o ambiente virtual

O ambiente virtual permite instalar as dependências do projeto sem interferir em outras aplicações Python do computador.

```bash
python -m venv venv
```

Para ativar no Windows usando o PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Se estiver usando o Prompt de Comando (CMD):

```bat
venv\Scripts\activate.bat
```

Após a ativação, o terminal exibirá `(venv)` antes do caminho atual.

### 7.6 Instalar as dependências

Com o ambiente virtual ativado, execute:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

O arquivo `requirements.txt` reúne as bibliotecas utilizadas pelo projeto.

### 7.7 Preparar o banco de dados

A configuração atual utiliza **SQLite**. O arquivo `db.sqlite3` é criado na raiz do projeto quando as migrações são aplicadas. Não é necessário instalar ou configurar um servidor MySQL.

Execute:

```bash
python manage.py makemigrations
python manage.py migrate
```

O repositório já contém arquivos de migração. Por isso, em uma instalação normal, basta aplicar as migrações com `migrate`. O comando `makemigrations` só deve ser executado quando houver alterações nos modelos que precisem gerar novas migrações.

### 7.8 Criar um usuário administrador (opcional)

Para acessar a área administrativa do Django:

```bash
python manage.py createsuperuser
```

Preencha as informações solicitadas pelo terminal.

### 7.9 Executar o projeto

```bash
python manage.py runserver
```

Se tudo estiver correto, o terminal indicará que o servidor está em execução. Abra o navegador e acesse:

**http://127.0.0.1:8000/**

### 7.10 Encerrar a execução

- Para interromper o servidor, pressione `CTRL + C` no terminal.
- Para desativar o ambiente virtual, execute:

```bash
deactivate
```

Para executar novamente, acesse a pasta do projeto, ative o ambiente virtual e inicie o servidor com `python manage.py runserver`.

---

# 8. Funcionamento da recuperação de senha

O PLANIF utiliza as páginas e os recursos de recuperação de senha disponibilizados pelo Django. O usuário informa o e-mail cadastrado e o sistema prepara uma mensagem contendo o link para redefinição da senha.

**Na configuração atual, o envio real por SMTP ainda não foi implementado.** O projeto utiliza o `django.core.mail.backends.console.EmailBackend`. Por isso, a mensagem de recuperação não chega à caixa de entrada: seu conteúdo, incluindo o link, é exibido diretamente no terminal em que o servidor Django está sendo executado.

### Como testar a recuperação de senha

1. Na tela de login, acesse a opção de recuperação de senha.
2. Informe o mesmo e-mail utilizado no cadastro.
3. Volte ao terminal em que o `runserver` está sendo executado.
4. Localize a mensagem enviada pelo Django e copie o link de redefinição exibido nela.
5. Caso o terminal tenha dividido o link em mais de uma linha, junte as partes, mantendo o endereço em uma única linha.
6. Se houver um sinal de `=` extra no final do link copiado, remova somente esse `=` excedente.
7. Cole o endereço corrigido no navegador. A página permitirá cadastrar e confirmar uma nova senha.

> **Atenção:** o `=` a ser removido é apenas o caractere excedente que aparece ao final do link no texto exibido no terminal. Não remova sinais que façam parte do endereço. O link de recuperação tem validade limitada; na configuração atual, ele expira após uma hora.

A utilização do terminal é uma solução de desenvolvimento e demonstração. A configuração de um serviço de e-mail real, com SMTP, ficou para uma etapa posterior do projeto.

---

# 9. Funcionamento das notificações

O PLANIF possui um sistema de lembretes associado aos eventos e às tarefas. Ao cadastrar ou editar um compromisso, o usuário pode escolher se deseja receber uma notificação e definir a antecedência.

Os lembretes são registrados no banco de dados com um horário previsto para envio e um status. O comando de gerenciamento `enviar_notificacoes` procura notificações pendentes cujo horário já chegou e executa o envio.

### Executar o verificador de notificações durante a demonstração

Para a demonstração do projeto, utilize:

```bash
python manage.py enviar_notificacoes --continuo
```

Com a opção `--continuo`, o comando verifica as notificações pendentes e repete a verificação a cada **60 segundos**. Mantenha esse processo em execução durante a demonstração. Para encerrá-lo, pressione `CTRL + C`.

### Execução em produção

Em produção, o comando seria agendado para ser executado automaticamente a cada minuto, sem a opção `--continuo`. Isso pode ser configurado pelo **cron**, em sistemas Linux, ou pelo **Agendador de Tarefas**, no Windows.

O comando a ser executado em cada agendamento é:

```bash
python manage.py enviar_notificacoes
```

> **Importante sobre os e-mails:** assim como na recuperação de senha, o envio de e-mails de notificação ainda utiliza o backend de console do Django. Portanto, durante o desenvolvimento, as mensagens são exibidas no terminal, e o envio real por SMTP permanece como melhoria futura.

---

# 10. Estrutura do projeto

O PLANIF segue a estrutura do framework Django, separando os módulos da aplicação, os arquivos estáticos, os templates e os comandos de gerenciamento.

```text
Projeto_PLANIF/
│
├── agenda/                         # Eventos, tarefas e calendários
│   ├── migrations/                 # Migrações do banco de dados
│   ├── models.py                   # Modelos de dados da agenda
│   ├── forms.py                    # Formulários de eventos, tarefas e calendários
│   ├── urls.py                     # Rotas do módulo
│   └── views.py                    # Lógica das páginas e operações da agenda
│
├── notificacoes/                   # Lembretes e notificações
│   ├── management/
│   │   └── commands/
│   │       └── enviar_notificacoes.py  # Comando de verificação dos lembretes
│   ├── migrations/
│   ├── models.py                   # Modelos de notificações
│   ├── servicos.py                 # Agendamento e consulta de lembretes
│   ├── urls.py
│   └── views.py
│
├── setup/                          # Configurações principais do Django
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── usuarios/                       # Cadastro, autenticação e perfil
│   ├── migrations/
│   ├── models.py
│   ├── forms.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   ├── css/                        # Estilos das páginas
│   ├── img/                        # Imagens utilizadas na aplicação
│   └── js/                         # Scripts de interatividade
│
├── templates/
│   ├── agenda/                     # Páginas da agenda
│   ├── notificacoes/               # Página de notificações
│   ├── usuarios/                   # Páginas de usuário e recuperação de senha
│   └── base.html                   # Estrutura compartilhada pelas páginas
│
├── .gitignore                      # Arquivos ignorados pelo Git
├── manage.py                       # Comandos administrativos do Django
├── requirements.txt                # Dependências Python
└── texto.txt                       # Arquivo auxiliar presente no projeto
```

### Principais diretórios e arquivos

| Diretório / arquivo | Descrição |
|---------------------|-----------|
| `agenda` | Gerencia eventos, tarefas, calendários e suas operações. |
| `notificacoes` | Registra, agenda e consulta os lembretes dos compromissos. |
| `notificacoes/management/commands` | Contém o comando que verifica e processa notificações pendentes. |
| `setup` | Reúne as configurações gerais e as rotas principais do projeto Django. |
| `usuarios` | Gerencia cadastro, autenticação, perfil e recuperação de senha. |
| `static` | Armazena CSS, imagens e JavaScript. |
| `templates` | Armazena os arquivos HTML utilizados nas páginas. |
| `manage.py` | Permite executar comandos administrativos do Django. |
| `requirements.txt` | Lista as dependências Python do projeto. |
| `.gitignore` | Define arquivos e pastas que não devem ser enviados ao Git. |

---

# 11. Equipe

| Integrante |
|------------|
| João Eduardo dos Santos Carvalho |
| Luiz Arthur Dantas Barbosa |
| Maria Letícia da Silva |
