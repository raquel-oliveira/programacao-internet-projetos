# Programação para Internet

Repositório agregador dos projetos da disciplina *Programação para internet*. 
Esse repositório apenas guarda um ponteiro para um commit específico de cada projeto.

### Projetos do 4 ano:
- PI-01	Acervos Literarios
- PI-02	SISTEMA DE AGENDA ONLINE PARA PROFESSORES DO IFRN - SÃO GONÇALO DO AMARANTE
- PI-03	SISTEMA DE CADASTRO PARA A MANUTENÇÃO DE MÁQUINAS NO LAMAC  (SICAM-LAMAC)
- PI-04	Gerenciamento em Tempo Real dos Ambientes Escolares
- PI-05	Sistema de análise e monitoramento para a Igreja Batista Betel
- PI-06	IFQUEST - Jogo do Aprendizado
- PI-07	Sistema de Gerenciamento da Biblioteca
- PI-08	Sistema de Gerenciamento de Barbearias
- PI-09	Sistema de gerenciamento de inventário
- PI-10	Plataforma de Avaliação Online
- PI-11	Sistema de denúncia e gestão de resíduos urbanos
### Projetos do 3 ano / Projeto integrador:
- PI-12	FDCA - Fila Digital do Centro de Aprendizagem
- PI-13	Sistema Web de Apoio ao NAPNE
- PI-14	Sistema de agendamento de assistemcial social
- PI-15	Gerenciamento de tarefas e clientes
- PI-16	Sistema de Agendamento para a Sala Individual de Estudos da Biblioteca
- PI-17	Sistema de Planejamento de Estudos (SIPE)
- PI-18	Gerenciamento de tarefas domésticas
- PI-19	Meu Saldo: Inteligência financeira para a nova geração
- PI-20	projeto leeper 
- PI-21	UBS web
- PI-22	Sistema de Gerenciamento de Financias 
- PI-23	Fernando Água e Gás - Plataforma de Gerenciamento e Vendas de Gás e Água
- PI-24	ARCH — Sistema de Estoque do LabMAKER (IFRN/SGA)
- PI-25	Planejamento Integrado do IF (PLANIF)
- PI-26	Sistema de Reserva de Cadeiras para Auditório
- PI-27	ADM NUARTE - Gerenciamento NUART

## Primeira vez 
### Para clonar o projeto com todos os submodulos
`git clone --recurse-submodules https://github.com/raquel-oliveira/programacao-internet-projetos.git`

ou (caso esteja com pressa e quero clonar os submodules em paralelo):

`git clone --recurse-submodules -j8 https://github.com/raquel-oliveira/programacao-internet-projetos.git`

### Clonou sem `--recursive-submodules`?
As pastas estarão vazias. Rode:

`git submodule update --init --recursive`

### Para clonar apenas uma turma ou só um projeto

```bash
git https://github.com/raquel-oliveira/programacao-internet-projetos.git
cd programacao-internet

# só a turma 3M
git submodule update --init --recursive "2026 3M/"

# só um projeto específico
git submodule update --init "2026 4V/PI-XX"
```

## Atualização
### Para atualizar todos os projetos
`git submodule update --remote --recursive`

### Para atualizar só uma turma

`git submodule update --remote "2026 3M/"
`

### Para atualizar só um projeto
`git submodule update --remote "2026 3M/PI-XX"`

## Sincronizar com o que está commitado aqui (depois de um git pull)

Quando alguém atualiza os ponteiros e você dá git pull neste repositório, os submodules não mudam sozinhos. Rode:

```bash
git pull
git submodule update --init --recursive
```

Ou faça tudo de uma vez:

`git pull --recurse-submodules`

Caso queira que o `git pull`, `git checkout` etc. sempre atualizem os submodules automaticamente, rode:

`git config submodule.recurse true`