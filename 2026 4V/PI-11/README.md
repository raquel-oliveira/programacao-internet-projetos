# EcoDenúncia

> Sistema de Denúncia e Gestão de Resíduos Urbanos

![Status](https://img.shields.io/badge/status-protótipo%20acadêmico-yellow)
![Front-end](https://img.shields.io/badge/front--end-HTML%20%7C%20CSS%20%7C%20JS-1a6b4f)
![IFRN](https://img.shields.io/badge/IFRN-PDS%20%E2%80%A2%20Grupo%206-blue)

<!-- Opcional: adicione aqui uma captura de tela da aplicação -->
<!-- ![Tela inicial do EcoDenúncia](docs/tela-inicial.png) -->

## Sumário

- [Descrição](#descrição)
- [Objetivos](#objetivos)
- [Funcionalidades](#funcionalidades)
- [Tecnologias utilizadas](#tecnologias-utilizadas)
- [Pré-requisitos](#pré-requisitos)
- [Instalação e execução](#instalação-e-execução)
- [Limitações do protótipo](#limitações-do-protótipo)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Equipe](#equipe)

---

## Descrição

O **EcoDenúncia** é um protótipo de aplicação web para **denúncia e gestão de resíduos urbanos**.

O problema que o projeto busca enfrentar é o descarte irregular de lixo e entulho em locais inadequados, que costuma ser difícil de registrar e acompanhar. Com o EcoDenúncia, o cidadão registra a ocorrência, sem precisar de login, informando seus dados, tipo, endereço, bairro e foto, e uma pessoa administradora acompanha cada denúncia e atualiza seu status.

> **Atenção:** esta entrega é um **protótipo acadêmico**, não um sistema pronto para produção. Os horários de coleta são **fictícios** e os registros de denúncia não representam dados oficiais. Veja as [limitações](#limitações-do-protótipo).

Projeto desenvolvido na disciplina de **PDS** do **IFRN**, pelo Grupo 6.

## Objetivos

**Objetivo geral:** facilitar o registro, o acompanhamento e a resolução de ocorrências de descarte irregular de resíduos urbanos.

**Objetivos específicos:**

- Permitir que o cidadão cadastre denúncias com título, tipo, endereço, bairro e foto;
- Vincular cada denúncia a uma pessoa pelo CPF, sem exibir os dados pessoais no site;
- Disponibilizar a consulta das denúncias, com pesquisa por bairro/título e filtro por status;
- Apoiar o registro da localização por meio da geolocalização do navegador;
- Permitir que a administração altere o status das denúncias;
- Apresentar indicadores resumidos das ocorrências;
- Armazenar as denúncias e as fotos na nuvem com o Supabase.

## Funcionalidades

| Funcionalidade | Descrição | Status |
|---|---|---|
| Cadastro de denúncia | Título, tipo, endereço, bairro, data e descrição, sem login | ✅ Disponível |
| Dados do denunciante | Nome, CPF e celular em tabela que o site não consegue ler | ✅ Disponível |
| Minhas denúncias | Consulta e exclusão das próprias denúncias com CPF e celular | ✅ Disponível |
| Foto da denúncia | Imagem de até 1,2 MB salva no Supabase Storage | ✅ Disponível |
| Geolocalização | Opcional; sugere o endereço e salva as coordenadas sem exibi-las | ✅ Disponível |
| Listagem de denúncias recentes | Cartões com foto, status e datas | ✅ Disponível |
| Pesquisa e filtro | Busca por título, bairro, endereço ou tipo e filtro por status | ✅ Disponível |
| Painel administrativo | Resumo por status, alteração de status e exclusão | ✅ Disponível (autenticação demonstrativa) |
| Indicadores | Registradas, em aberto e resolvidas | ✅ Disponível |
| Persistência dos dados | Banco de dados na nuvem (Supabase) | ✅ Disponível |
| Calendário de coleta | Dias e períodos de coleta | 🚧 Parcial (exemplos fictícios) |
| Autenticação segura | Login administrativo com Supabase Auth | 📅 Prevista |
| Relatórios por período/bairro | Relatórios filtrados | 📅 Prevista |

## Tecnologias utilizadas

| Categoria | Tecnologia |
|---|---|
| Linguagens | HTML, CSS, JavaScript e SQL |
| Banco de dados | Supabase (PostgreSQL) |
| Armazenamento de fotos | Supabase Storage |
| Endereço pela localização | Nominatim (© OpenStreetMap) |
| Ferramentas | Git, GitHub, VS Code (extensão Live Server) |
| Navegadores | Chrome, Firefox ou Edge atualizados |

## Pré-requisitos

- Um **navegador moderno** (Chrome, Firefox ou Edge);
- **Internet**, porque os dados ficam no Supabase;
- Recomendado: [VS Code](https://code.visualstudio.com/) com a extensão **Live Server**.

Não é necessário instalar dependências nem compilar o projeto.

## Instalação e execução

### 1. Obter o projeto

```bash
git clone https://github.com/ericcaetano-crypto/Ecodenuncia.git
cd Ecodenuncia/Codigo_EcoDenuncia_Grupo6
```

Ou baixe o ZIP pelo GitHub (**Code → Download ZIP**) e extraia todos os arquivos.

### 2. Preparar o banco de dados (uma única vez)

A URL e a chave pública do Supabase ficam no começo do `app.js`. O projeto precisa da tabela `reports` e do bucket público `report-photos`.

No painel do Supabase, abra **SQL Editor → New query**, cole o conteúdo de `pessoas.sql` e clique em **Run**. Em seguida, faça o mesmo com `minhas_denuncias.sql`. Pule os arquivos que o banco do grupo já tiver recebido.

### 3. Abrir a aplicação

No VS Code, clique com o botão direito em `index.html` → *Open with Live Server*.

### 4. Acessar a área administrativa

Clique em **Área administrativa** e use as credenciais demonstrativas:

| Campo | Valor |
|---|---|
| Usuário | `admin` |
| Senha | `admin123` |

Os dados pessoais **não** aparecem nesse painel. Quem tem acesso ao projeto no Supabase os consulta em `denuncias_com_pessoas`.

### Roteiro rápido de teste

1. Cadastre uma denúncia com dados fictícios (exemplo de CPF: `529.982.247-25`).
2. Confira se ela aparece em **Denúncias recentes**, sem os dados pessoais.
3. No Supabase, confira o registro em `denuncias_com_pessoas`.
4. Use a busca e o filtro de status.
5. No painel administrativo, marque a denúncia como **Resolvida** e confira os indicadores.
6. Recarregue a página e confirme que os dados continuam lá.

## Limitações do protótipo

- A autenticação administrativa é **apenas demonstrativa**: a senha fica visível no código;
- Se as regras do Supabase permitem alterar e excluir com a chave pública, qualquer pessoa pode fazer isso, mesmo sem o login;
- Sem login do cidadão, não é possível confirmar se o CPF pertence a quem enviou;
- Se o CPF já estiver cadastrado, o nome e o celular antigos são mantidos;
- Excluir uma denúncia não apaga a foto nem o cadastro da pessoa;
- Quem souber o CPF e o celular de uma pessoa consegue ver e excluir as denúncias dela;
- O calendário de coleta contém **exemplos fictícios**;
- Dados pessoais seguem a **LGPD**: use apenas dados fictícios nos testes.

---

## Estrutura do projeto

```
Ecodenuncia/
├── README.md                  # Apresentação do projeto
└── Codigo_EcoDenuncia_Grupo6/
    ├── index.html             # Interface do sistema
    ├── style.css              # Estilos responsivos
    ├── app.js                 # Funcionamento da página e integração com o Supabase
    ├── pessoas.sql            # Tabela de pessoas e função de envio
    ├── minhas_denuncias.sql   # Consulta e exclusão pelo denunciante
    └── README.md              # Detalhes do código e do banco
```

---

## Equipe

**Grupo 6 — PDS — IFRN**

| Integrantes |
|---|
| Samuellyson Jacó Guilherme de Lima |
| Pedro Lucas Teixeira Torres |
| Eric Caetano Nunes |
| José Henrique da Silva |

**Professora:** Raquel Lopes de Oliveira
