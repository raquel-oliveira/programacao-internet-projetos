# Sistema de Gestão de Inventário do LabMaker

Sistema web responsivo para o gerenciamento, controle e rastreabilidade do estoque interno do LabMaker do Instituto Federal de Educação, Ciência e Tecnologia do Rio Grande do Norte (IFRN) – Campus São Gonçalo do Amarante.

## Sobre o Projeto

O LabMaker é um ambiente de desenvolvimento e prototipagem com fluxo diário de insumos, ferramentas e componentes eletroeletrônicos. A ausência de uma ferramenta automatizada de controle gerava desfalques de materiais críticos, dificuldade no acompanhamento de devoluções de ferramentas permanentes e falta de histórico para o planejamento de compras.

### Objetivos

* **Objetivo Geral:** Automatizar o registro de movimentações e o monitoramento do estoque mínimo do LabMaker.
* **Objetivos Específicos:**
  * Garantir a rastreabilidade das movimentações de materiais, associando-as ao responsável e ao setor de destino;
  * Automatizar a identificação de itens abaixo do ponto de reposição por meio de alertas visuais na interface;
  * Disponibilizar uma interface de fluxo rápido para otimizar o tempo de registro de saídas de materiais.

## Escopo do Sistema

### Funcionalidades contempladas
* Cadastro e categorização de itens do inventário;
* Registro de movimentações de entrada, retirada e devolução;
* Identificação do usuário requisitante (nome e matrícula) e seu respectivo setor institucional;
* Geração de alertas visuais de estoque crítico (Gestão de Estoque Máximo-Mínimo);
* Emissão de relatórios gerenciais de consumo por período e por setor.

### Fora de escopo
* Módulos de gestão financeira;
* Emissão de notas fiscais;
* Integração com sistemas legados de compras corporativas.

## Requisitos do Sistema

### Requisitos Funcionais (RF)

| ID | Funcionalidade | Descrição | Prioridade |
| :--- | :--- | :--- | :---: |
| RF01 | Gerenciamento de Itens | Cadastro, alteração e exclusão de itens contemplando nome, categoria, quantidade atual, estoque mínimo e localização física. | Alta |
| RF02 | Registro de Retirada | Registro de saídas de materiais exigindo nome do requisitante, matrícula, setor de destino e quantidade. | Alta |
| RF03 | Registro de Devolução | Registro de devoluções de itens classificados como permanentes ou ferramentas. | Alta |
| RF04 | Alerta de Estoque Baixo | Alertas visuais na interface principal sempre que o saldo de um item for igual ou inferior ao estoque mínimo configurado. | Média |
| RF05 | Geração de Relatórios | Emissão de relatórios consolidados de consumo segregados por período e por setor institucional. | Média |
| RF06 | Sistema de Busca | Consulta de itens do inventário por meio de filtros de busca por nome, código ou categoria. | Baixa |

### Requisitos Não Funcionais (RNF)

| ID | Critério | Descrição |
| :--- | :--- | :--- |
| RNF01 | Usabilidade | A interface de retirada rápida de materiais deve permitir que a operação seja concluída em até quatro interações na tela. |
| RNF02 | Responsividade | O sistema deve ser compatível e otimizado para computadores, tablets e smartphones. |
| RNF03 | Disponibilidade | Operação contínua, 24 horas por dia, 7 dias por semana ($24/7$). |

## Modelagem e Perfis de Acesso

### Atores
* **Administrador:** Responsável pelo cadastro, atualização e remoção de materiais e usuários, além da geração de relatórios.
* **Usuário (Aluno, Professor ou Técnico):** Responsável por consultar materiais disponíveis e registrar empréstimos, devoluções e retiradas.

### Entidades Principais
* **Usuário:** `id`, `nome`, `matrícula`, `tipo`, `login`, `senha`
* **Material:** `id`, `nome`, `categoria`, `quantidade`, `localização`
* **Empréstimo:** `id`, `dataEmprestimo`, `dataDevolucao`, `status`
* **Movimentação:** `id`, `tipo`, `data`, `quantidade`
* **Relatório:** `id`, `tipo`

## Tecnologias e Metodologia

* **Back-end:** Python com framework Django
* **Banco de Dados:** Sistema Gerenciador de Banco de Dados Relacional (SGBD)
* **Prototipagem:** Figma
* **Metodologia:** Scrum, com desenvolvimento incremental priorizando o módulo de movimentação de materiais.
* **Conformidade Legal:** Tratamento e armazenamento de dados de identificação (nome e matrícula) alinhados à Lei Geral de Proteção de Dados Pessoais (LGPD – Lei nº 13.709/2018).

## Como Executar o Projeto

Pré-requisitos: Python 3.10+ e Git instalados no ambiente.

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/inventario-labmaker-ifrn.git
   cd inventario-labmaker-ifrn
   ```

2. Crie e ative o ambiente virtual:
   ```bash
   # Linux/macOS
   python3 -m venv venv
   source venv/bin/activate

   # Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Aplique as migrações do banco de dados:
   ```bash
   python manage.py migrate
   ```

5. Crie um usuário administrador:
   ```bash
   python manage.py createsuperuser
   ```

6. Inicie o servidor local:
   ```bash
   python manage.py runserver
   ```
   A aplicação ficará disponível em `http://127.0.0.1:8000/`.

## Autores

Projeto desenvolvido no IFRN – Campus São Gonçalo do Amarante (2026):

* Emily Gabrielle Souza Ananias
* Jenyffer Wilhiane Medeiros da Silva
* Albert Lucas Sousa da Silveira