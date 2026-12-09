![][image1]

Professora: Camila Taumaturgo Projeto de desenvolvimento de software

Turma: INFO 3M Data: 04/05/2026

**Aluno1: Arthur Guilherme Aluno2: Artur Luis**

**Sistema de controle do LEEPER**

Sumário

Sumário

1. [INTRODUÇÃO	4](#introdução)

   1. [JUSTIFICATIVA	4](#justificativa)

   2. [ESCOPO	5](#escopo)

   3. [OBJETIVOS	5](#objetivos)

2. [FUNDAMENTAÇÃO E CONTEXTO	5](#fundamentação-e-contexto)

   1. [Sistemas semelhantes	5](#sistemas-semelhantes)

   2. [Referências teóricas e normativas	7](#referências-teóricas-e-normativas)

3. [PLANEJAMENTO	7](#planejamento)

   1. [Visão geral do planejamento	7](#visão-geral-do-planejamento)

   2. [Metodologia adotada	8](#metodologia-adotada)

   3. [Recursos utilizados	8](#recursos-utilizados)

4. [LEVANTAMENTO DE REQUISITOS	8](#levantamento-de-requisitos)

   1. [Técnicas de elicitação	8](#técnicas-de-elicitação)

   2. [Requisitos funcionais	9](#requisitos-funcionais)

   3. [Requisitos não funcionais	10](#requisitos-não-funcionais)

   4. [Regras de negócio	10](#regras-de-negócio)

5. [MODELAGEM DO SISTEMA	11](#modelagem-do-sistema)

   1. [Diagrama de casos de uso	11](#diagrama-de-casos-de-uso)

   2. [Especificação dos casos de uso	12](#especificação-dos-casos-de-uso)

   3. [Diagrama de classes	14](#diagrama-de-classes)

   4. [Diagrama de sequência	14](#diagrama-de-sequência)

6. [PROTOTIPAÇÃO DA INTERFACE	14](#prototipação-da-interface)

   1. [Protótipos de tela	14](#protótipos-de-tela)

   2. [Critérios de usabilidade	14](#critérios-de-usabilidade)

   3. [Justificativa das escolhas de design	14](#justificativa-das-escolhas-de-design)

7. [IMPLEMENTAÇÃO	14](#implementação)

8. [RESULTADOS FINAIS	15](#resultados-finais)

9. [CONSIDERAÇÕES FINAIS	15](#considerações-finais)

10. [FUTUROS TRABALHOS	16](#futuros-trabalhos)

1. ### **INTRODUÇÃO** {#introdução}

O presente projeto tem como objetivo melhorar a organização do inventário do LEEPER (Laboratório de Eletrônica, Eletricidade, Projetos e Energias Renováveis), um espaço destinado à realização de práticas relacionadas à eletrônica, eletricidade instrumental e desenvolvimento de projetos. O laboratório conta com diversos componentes elétricos, equipamentos e bancadas com circuitos utilizados nas atividades práticas.

A proposta tem como finalidade aprimorar o controle, armazenamento e distribuição dos materiais disponíveis no laboratório, facilitando o acesso aos recursos necessários para professores e alunos. O projeto surgiu a partir da observação de dificuldades na organização dos componentes, materiais sem identificação e acúmulo de itens que acabam não sendo utilizados, incluindo sucatas.

Dessa forma, busca-se criar uma melhor organização do inventário do LEEPER, contribuindo para um ambiente mais eficiente, funcional e adequado para a realização das práticas laboratoriais.

1. JUSTIFICATIVA

   * Relevância acadêmica, social e técnica.

O projeto apresenta grande relevância acadêmica, social e técnica, pois o LEEPER é o principal espaço destinado às práticas de eletrônica e eletricidade instrumental no campus. O laboratório desempenha um papel fundamental na formação dos alunos dos cursos relacionados à área tecnológica, fornecendo equipamentos, componentes e infraestrutura para atividades práticas e desenvolvimento de projetos.

A implementação de uma solução para organização do inventário contribui para a melhoria do ambiente de aprendizagem, facilitando o acesso aos materiais necessários e aumentando a eficiência das atividades realizadas no laboratório.

* Por que o problema merece ser tratado.

A falta de organização adequada dos materiais do LEEPER pode causar dificuldades durante as práticas, como atrasos, perda de componentes e interrupções das atividades devido à dificuldade de localizar ou controlar os recursos disponíveis. Dessa forma, torna-se necessário desenvolver uma solução que permita um melhor gerenciamento dos materiais, promovendo um ambiente mais organizado e funcional para todos os usuários.

2. ESCOPO

   * O que o sistema web irá resolver.

O sistema web tem como objetivo auxiliar na organização do inventário do LEEPER, oferecendo um meio de registrar, consultar e acompanhar os materiais disponíveis no laboratório. A solução busca reduzir problemas relacionados à falta de controle sobre os componentes, ausência de registros de movimentação e dificuldade na identificação da localização dos materiais.

* Limites claros do projeto

O desenvolvimento do sistema possui limitações relacionadas à disponibilidade de recursos financeiros e infraestrutura tecnológica, pois o projeto será realizado sem fins lucrativos e com recursos já disponíveis no laboratório. Inicialmente, o sistema dependerá de atualizações manuais, pois não contará com integração a tecnologias de automação ou dispositivos IoT para monitoramento automático dos materiais.

3. OBJETIVOS

   * Objetivo geral

Desenvolver uma solução para melhorar a organização e o gerenciamento dos materiais disponíveis no LEEPER, facilitando o controle do inventário e o acesso aos recursos do laboratório.

* Objetivos específicos

Organizar os componentes eletrônicos e materiais utilizados nas práticas laboratoriais; melhorar o controle de entrada e saída de recursos; auxiliar na identificação e separação de materiais reutilizáveis e sucatas; e proporcionar maior eficiência na utilização dos recursos disponíveis.

2. ### **FUNDAMENTAÇÃO E CONTEXTO** {#fundamentação-e-contexto}

   1. Sistemas semelhantes

Como referência de sistemas semelhantes, foi analisado o funcionamento de plataformas de gerenciamento de inventário, como o sistema da Paytrack, que apresenta recursos voltados ao controle e acompanhamento de ativos.

* Levantamento de soluções existentes.

Foram analisadas soluções voltadas ao gerenciamento e controle de inventários, incluindo sistemas digitais de controle de estoque e plataformas de gerenciamento de ativos. Essas ferramentas normalmente permitem o cadastro de itens, acompanhamento da quantidade disponível, registro de movimentações e geração de relatórios para auxiliar na tomada de decisões.

Entre as soluções existentes, existem sistemas mais completos voltados para empresas, que possuem recursos avançados como integração com dispositivos de rastreamento, automação de entradas e saídas e controle detalhado de patrimônio. Também existem alternativas mais simples, como planilhas eletrônicas e registros manuais, que são utilizadas devido ao baixo custo e facilidade de implementação.

Apesar da existência dessas soluções, foi identificado que muitas delas não atendem completamente às necessidades específicas do LEEPER, pois o laboratório possui uma dinâmica própria, envolvendo componentes eletrônicos de baixo custo, materiais de uso frequente, equipamentos permanentes e itens destinados a reaproveitamento.

* Comparação crítica entre as alternativas analisadas.

As soluções automatizadas apresentam vantagens relacionadas à praticidade, precisão dos registros e redução da necessidade de atualizações manuais. Entretanto, normalmente possuem custos mais elevados de implantação e podem exigir infraestrutura adicional, tornando sua aplicação menos viável para a realidade atual do laboratório.

Por outro lado, métodos manuais, como planilhas, apresentam baixo custo e facilidade de adaptação, porém dependem diretamente da colaboração dos usuários para manter os dados atualizados, podendo gerar inconsistências ao longo do tempo.

Diante disso, o sistema proposto busca equilibrar organização e viabilidade, oferecendo uma solução específica para o LEEPER, com funcionalidades voltadas ao controle dos materiais do laboratório, sem depender de investimentos elevados em automação.

* Limitações encontradas nos sistemas semelhantes.

A principal limitação do projeto está relacionada aos recursos disponíveis para desenvolvimento, impedindo a implementação de tecnologias mais avançadas de automação. Dessa forma, o sistema será desenvolvido considerando a realidade e os recursos existentes no laboratório.

2. ## Referências teóricas e normativas {#referências-teóricas-e-normativas}

   * Conceitos de engenharia de software aplicados ao projeto.

Aplicação do modelo **MVC (Model-View-Controller)** para separação de responsabilidades e facilidade de manutenção.

* Referências do PPC, ementa e materiais da disciplina.

Conceitos de **PEPS (Primeiro que Entra, Primeiro que Sai)** aplicados à organização de componentes eletrônicos.

* Bases que sustentam as decisões do projeto.

Alinhamento com a **ISO/IEC 25010**, que trata da qualidade de produto de software, focando em usabilidade e funcionalidade.

3. ### **PLANEJAMENTO** {#planejamento}

   1. Visão geral do planejamento

      * Organização das etapas do desenvolvimento.

1. **Levantamento e Análise:** Definição do que o sistema precisa ter.

2. **Design e Modelagem:** Criação de diagramas e protótipos visuais.

3. **Desenvolvimento (Coding):** Codificação do frontend e backend.

4. **Testes e Entrega:** Verificação de bugs e homologação no laboratório.

   * Cronograma ou fases do projeto**.**

O desenvolvimento do projeto não seguirá um cronograma fixo e linear, pois será conduzido com base em uma abordagem ágil utilizando princípios do Scrum. Dessa forma, as atividades serão organizadas em ciclos de desenvolvimento (sprints), permitindo maior flexibilidade para ajustes conforme novas necessidades forem identificadas durante o processo.

As etapas do projeto serão conduzidas de maneira contínua, envolvendo levantamento de requisitos, planejamento das funcionalidades, desenvolvimento, testes e melhorias incrementais. A prioridade das atividades será definida conforme a importância de cada funcionalidade para o funcionamento do sistema, permitindo que o produto evolua de acordo com as demandas identificadas no laboratório.

Esse modelo possibilita uma adaptação mais eficiente às mudanças, evitando restrições de um cronograma rígido e garantindo entregas progressivas ao longo do desenvolvimento.

2. Metodologia adotada

   * Processo de desenvolvimento utilizado**.**

O projeto utilizará uma adaptação da metodologia ágil Scrum, permitindo o desenvolvimento em ciclos menores, com acompanhamento frequente das atividades e realização de melhorias contínuas. Para controle das tarefas será utilizado o modelo Kanban, permitindo visualizar o andamento de cada atividade, organizar prioridades e acompanhar o progresso do desenvolvimento.

* Forma de acompanhamento das atividades.

O acompanhamento das atividades será realizado utilizando ferramentas de gerenciamento de projetos baseadas no modelo Kanban, permitindo visualizar o progresso de cada etapa do desenvolvimento. As tarefas serão organizadas em um quadro dividido por estados, como “A fazer”, “Em desenvolvimento” e “Concluído”, facilitando o controle das atividades pendentes e realizadas. Também será realizado um acompanhamento contínuo das entregas, verificando se cada funcionalidade desenvolvida atende aos requisitos levantados. Alterações, correções e melhorias identificadas durante o desenvolvimento serão registradas e priorizadas para garantir a evolução adequada do sistema.

3. Recursos utilizados

   * Ferramentas, tecnologias e ambientes.

Para o desenvolvimento serão utilizados os computadores disponíveis no laboratório e dispositivos móveis para realização de testes de compatibilidade e responsividade. O sistema foi desenvolvido na linguagem Python com o framework Django, banco de dados SQLite e interface construída com HTML e Bootstrap 5, e o código é versionado com Git e hospedado no GitHub.

As ferramentas utilizadas incluem o Visual Studio Code para desenvolvimento, Figma para criação dos protótipos de interface e ferramentas como Astah ou Lucidchart para elaboração de diagramas do sistema.

* Equipe, se houver, e papéis assumidos.

**Artur Luis e Arthur Guilherme**

4. ### **LEVANTAMENTO DE REQUISITOS** {#levantamento-de-requisitos}

   1. ## Técnicas de elicitação {#técnicas-de-elicitação}

      * Entrevistas, observação, análise documental, questionários ou outras.

A coleta de requisitos foi realizada por meio de entrevistas não estruturadas com o professor responsável pelo LEEPER e observação direta da rotina do laboratório. Essa análise permitiu identificar dificuldades relacionadas ao armazenamento, localização e controle dos materiais utilizados nas atividades práticas.

2. ## Requisitos funcionais {#requisitos-funcionais}

   * O que o sistema deve fazer.

O sistema deverá disponibilizar funcionalidades que permitam o gerenciamento dos materiais presentes no LEEPER, possibilitando o cadastro de componentes e equipamentos utilizados nas atividades práticas do laboratório. Para cada material registrado, deverão ser armazenadas informações importantes como nome, quantidade disponível, categoria e localização dentro do espaço físico, facilitando a identificação e o acesso aos recursos.

Além disso, o sistema deverá permitir que os usuários realizem consultas aos materiais cadastrados por meio de mecanismos de busca, utilizando informações como nome do componente ou identificação atribuída ao item. Essa funcionalidade tem como objetivo reduzir o tempo gasto na procura por materiais e melhorar a eficiência durante as práticas laboratoriais.

A aplicação também deverá possuir um controle das movimentações dos materiais, registrando todas as entradas e saídas realizadas no inventário. Para cada movimentação, o sistema deverá armazenar dados como o usuário responsável pela retirada ou devolução e a data em que a ação ocorreu, garantindo maior rastreabilidade e controle sobre a utilização dos recursos do laboratório.

O sistema deverá ainda possuir um mecanismo de alerta para indicar quando determinados materiais considerados essenciais atingirem uma quantidade mínima definida, auxiliando no planejamento de reposição e evitando a falta de componentes necessários para a realização das atividades.

Por fim, a plataforma deverá permitir o cadastro de usuários com diferentes perfis de acesso, como alunos e professores, possibilitando um melhor gerenciamento das permissões e garantindo que cada usuário utilize o sistema de acordo com sua função dentro do laboratório.

* Listagem numerada e objetiva.

**RF01:** O sistema deve permitir o cadastro de materiais contendo informações como nome, quantidade, categoria e localização.

**RF02:** O sistema deve permitir a consulta de materiais por meio de busca por nome ou identificação.

**RF03:** O sistema deve registrar movimentações de entrada e saída de materiais, armazenando informações como usuário responsável e data da movimentação.

**RF04:** O sistema deve emitir alertas quando materiais essenciais atingirem uma quantidade mínima definida.

**RF05:** O sistema deve permitir o cadastro de usuários, diferenciando perfis como alunos e professores.

3. ## Requisitos não funcionais {#requisitos-não-funcionais}

   * Desempenho, usabilidade, segurança, compatibilidade e manutenção.

**RNF01 (Usabilidade):** O sistema deve possuir uma interface simples e intuitiva, permitindo que os usuários realizem operações comuns de forma rápida.

**RNF02 (Disponibilidade):** O sistema deve estar disponível por meio de navegador em dispositivos conectados à rede utilizada pelo laboratório.

**RNF03 (Segurança):** O sistema deve restringir alterações no inventário apenas a usuários autorizados.

4. ## Regras de negócio {#regras-de-negócio}

   * Restrições e condições específicas do domínio.

**RN01:** O acesso aos materiais deve seguir critérios definidos pelo laboratório, garantindo que os recursos sejam utilizados de forma adequada.

**RN02:** Materiais classificados como sucata devem possuir um controle diferenciado, pois podem ser destinados a reaproveitamento ou descarte.

**RN03:** Equipamentos de uso permanente, como instrumentos de medição, devem possuir registro de retirada e devolução para garantir controle do patrimônio.

5. # **MODELAGEM DO SISTEMA** {#modelagem-do-sistema}

   1. ## Diagrama de casos de uso {#diagrama-de-casos-de-uso}

      * Atores principais.

O sistema possui dois atores humanos e um ator de sistema. O Professor é o ator com maior nível de permissão, responsável pelas operações administrativas do laboratório. O Aluno é o ator com acesso restrito, podendo consultar materiais e registrar movimentações, mas sem poder alterar o inventário ou gerenciar usuários. O Sistema é um ator secundário que age de forma automática, disparando alertas quando as condições definidas nas regras de negócio são atingidas.

* Casos de uso e seus relacionamentos.

O ator Aluno se relaciona com os casos de uso Consultar Material e Registrar Movimentação. O ator Professor herda esses mesmos relacionamentos e se relaciona adicionalmente com Cadastrar Material, Cadastrar Usuário e Gerenciar Alertas. O ator Sistema se relaciona exclusivamente com Emitir Alerta, que é incluído automaticamente pelo caso de uso Registrar Movimentação sempre que a quantidade de um material cai abaixo do mínimo definido, representando uma relação de include entre esses dois casos de uso.

* Justificativa das funcionalidades representadas.

Cada caso de uso corresponde diretamente a um requisito funcional levantado. Consultar Material atende ao RF02, Registrar Movimentação atende ao RF03, Cadastrar Material atende ao RF01, Emitir Alerta atende ao RF04 e Cadastrar Usuário atende ao RF05. A separação de permissões entre Aluno e Professor reflete diretamente a RN01 e o RNF03, que exigem que alterações no inventário sejam restritas a usuários autorizados.  
![][image2]

2. ## Especificação dos casos de uso {#especificação-dos-casos-de-uso}

   * Fluxo principal.

     * Fluxos alternativos.

     * Exceções e pré/pós-condições.

**UC01 — Consultar Material**

Pré-condição: o usuário deve estar autenticado no sistema. O fluxo principal começa quando o usuário acessa a tela de consulta, insere um nome ou identificador do material e o sistema retorna os resultados correspondentes com informações de quantidade, categoria e localização. Como fluxo alternativo, caso o usuário não informe nenhum critério de busca, o sistema exibe a listagem completa de materiais cadastrados. A exceção ocorre quando nenhum material corresponde ao critério informado, e o sistema deve exibir uma mensagem indicando que o item não foi encontrado. Pós-condição: o usuário visualiza as informações do material desejado.

**UC02 — Registrar Movimentação**

Pré-condição: o usuário deve estar autenticado e o material deve estar previamente cadastrado. O fluxo principal começa quando o usuário seleciona um material, informa o tipo de movimentação (entrada ou saída) e confirma a operação. O sistema registra a movimentação com data, hora e identificação do usuário, e atualiza a quantidade disponível do material. Como fluxo alternativo, no caso de uma devolução de equipamento permanente, o sistema deve registrar a devolução vinculada ao registro de retirada original, conforme exige a RN03. A exceção ocorre quando o usuário tenta registrar uma saída de um material com quantidade zero, e o sistema deve bloquear a operação e exibir um aviso. Após o registro, o sistema verifica automaticamente se a quantidade resultante atingiu o mínimo definido e, em caso positivo, aciona o UC05. Pós-condição: a movimentação é registrada e o estoque atualizado.

**UC03 — Cadastrar Material**

Pré-condição: o usuário deve estar autenticado com perfil de Professor. O fluxo principal consiste no Professor acessar o formulário de cadastro, preencher os campos de nome, quantidade, categoria, localização, tipo (comum, sucata ou permanente) e quantidade mínima, e confirmar o registro. O sistema valida os dados e salva o material. Como fluxo alternativo, o Professor pode editar um material já cadastrado, alterando qualquer um desses atributos. A exceção ocorre quando campos obrigatórios não são preenchidos, e o sistema deve indicar quais campos estão faltando sem salvar o registro. Pós-condição: o material está disponível para consulta e movimentação.

**UC04 — Cadastrar Usuário**

Pré-condição: o ator deve ser um Professor autenticado. O fluxo principal consiste no Professor acessar o módulo de gerenciamento de usuários, preencher os dados do novo usuário como nome, e-mail e perfil (Aluno ou Professor), e confirmar o cadastro. O sistema cria a conta e define as permissões correspondentes ao perfil escolhido. A exceção ocorre quando o email informado já está associado a uma conta existente, e o sistema deve alertar o Professor sem criar um registro duplicado. Pós-condição: o novo usuário pode autenticar-se no sistema com as permissões do perfil atribuído.

**UC05 — Emitir Alerta**

Pré-condição: uma movimentação de saída deve ter sido registrada e a quantidade resultante do material deve ser igual ou inferior à quantidade mínima definida. Este caso de uso não é iniciado diretamente por um ator humano, sendo sempre disparado pelo sistema como consequência do UC02. O fluxo principal consiste no sistema identificar a condição de estoque mínimo atingido, gerar um alerta associado ao material em questão e torná-lo visível para os usuários com perfil de Professor. Não há fluxos alternativos relevantes. A exceção ocorre quando o alerta para aquele material já está ativo e ainda não foi resolvido, caso em que o sistema não deve gerar um alerta duplicado. Pós-condição: o alerta está registrado e o Professor está ciente da necessidade de reposição do material.

3. ## Diagrama de classes {#diagrama-de-classes}

![][image3]

4. ## Diagrama de sequência {#diagrama-de-sequência}

![][image4]

6. ### **PROTOTIPAÇÃO DA INTERFACE** {#prototipação-da-interface}

   1. ## Protótipos de tela {#protótipos-de-tela}

      * Tela inicial.

![][image5]

* Telas de cadastro, consulta, edição e relatórios, se aplicável.

![][image6]

## 

## ![][image7]![][image8]

2. ## Critérios de usabilidade {#critérios-de-usabilidade}

   * Clareza visual.

     * Navegação intuitiva.

     * Consistência entre telas.

   3. ## Justificativa das escolhas de design {#justificativa-das-escolhas-de-design}

      * Organização dos elementos.

      * Adequação ao público-alvo.

7. # **IMPLEMENTAÇÃO** {#implementação}

* Arquitetura da solução

O sistema foi implementado como uma aplicação web monolítica em **Django**, que adota o padrão **MTV (Model-Template-View)**, equivalente ao MVC apresentado na fundamentação: os *models* representam a camada de dados (Model), os *templates* HTML compõem a camada de apresentação (View) e as *views* em conjunto com o arquivo de rotas (`urls.py`) cumprem o papel de controlador (Controller).

O código está organizado em um projeto de configuração (`setup`) e três módulos (apps Django), cada um com responsabilidade própria:

| Módulo | Responsabilidade |
| :---- | :---- |
| `setup` | Configurações gerais (banco de dados, idioma, autenticação, rotas raiz). |
| `usuarios` | Modelo de usuário personalizado, perfis de acesso, login/logout, listagem e cadastro de usuários. |
| `materiais` | Modelo `Material` e listagem do inventário com destaque de estoque baixo. |
| `movimentacoes` | Modelo `Movimentacao` e listagem do histórico de entradas e saídas. |

A relação entre frontend, backend e banco de dados segue o fluxo abaixo: o navegador envia a requisição, o roteador (`urls.py`) a encaminha para a *view* correspondente, que consulta ou grava os dados por meio do ORM do Django no banco SQLite e entrega o resultado a um *template*, que gera a página HTML exibida ao usuário.

```
Navegador → urls.py → view (@login_required) → ORM → SQLite
                              ↓
                  template (base.html + Bootstrap) → página HTML
```

O modelo de dados implementado possui três entidades, correspondentes ao diagrama de classes:

* **Usuario**: estende o `AbstractUser` do Django, acrescentando os campos `perfil` (Aluno ou Professor/Moderador), `curso`, `turma`, `matricula` e `departamento`, além do método `is_professor()`.

* **Material**: possui `nome`, `descricao`, `quantidade`, `estoque_minimo` (padrão 5) e `criado_em`.

* **Movimentacao**: relaciona um `Material` e um `Usuario` (ambos com `on_delete=PROTECT`, impedindo a exclusão de registros que possuam histórico), com `tipo` (Entrada ou Saída), `quantidade`, `data_movimentacao` (preenchida automaticamente) e `observacao`.

Estrutura de pastas do repositório:

```
proojeto-leeper/
├── manage.py
├── requirements.txt
├── setup/            # configurações e rotas principais
├── usuarios/         # models, forms, views, urls, admin
├── materiais/        # models, views, urls, admin
├── movimentacoes/    # models, views, urls, admin
├── templates/        # base.html + páginas de cada módulo
└── static/           # css/ e js/
```

* Tecnologias empregadas

| Categoria | Tecnologia |
| :---- | :---- |
| Linguagem | Python 3 |
| Framework web | Django 6.1 |
| Banco de dados | SQLite (arquivo `db.sqlite3`, não versionado) |
| Interface | HTML5, Django Template Language, Bootstrap 5.3.0 e Bootstrap Icons 1.11.0 (via CDN) |
| Dependências (`requirements.txt`) | Django 6.1, asgiref 3.12.1, sqlparse 0.6.0, tzdata 2026.3 |
| Ferramentas | Visual Studio Code, Git e GitHub (repositório `Arthur3432/proojeto-leeper`), Figma e Astah/Lucidchart |

O sistema está configurado com idioma `pt-br`, fuso horário `America/Sao_Paulo`, modelo de usuário customizado (`AUTH_USER_MODEL = 'usuarios.Usuario'`) e a chave secreta lida da variável de ambiente `SECRET_KEY`. As rotas de login e redirecionamento (`LOGIN_URL`, `LOGIN_REDIRECT_URL` e `LOGOUT_REDIRECT_URL`) também estão definidas nas configurações.

* Principais funcionalidades implementadas

O desenvolvimento ocorreu entre 28/08/2026 e 06/11/2026, em seis commits. As partes efetivamente desenvolvidas foram:

* **Autenticação:** tela de login própria (`/usuarios/login/`) com mensagem de erro para credenciais inválidas, logout e proteção de todas as páginas com `@login_required`, redirecionando usuários não autenticados para o login.

* **Gestão de usuários:** modelo de usuário personalizado com perfis de acesso (Aluno e Professor/Moderador), listagem de usuários com identificação visual do perfil, formulário de cadastro (`CustomUserCreationForm`) com validação de senha do Django e painel administrativo customizado com os campos específicos do LEEPER.

* **Gestão de materiais:** modelo `Material`, tela de listagem com identificação, nome, quantidade, estoque mínimo e status, e cadastro de itens pelo painel administrativo do Django.

* **Controle de movimentações:** modelo `Movimentacao` com registro do material, do usuário responsável, do tipo, da quantidade, da data e de observações; tela de listagem ordenada da movimentação mais recente para a mais antiga; registro de movimentações pelo painel administrativo.

* **Alerta de estoque mínimo:** na listagem de materiais, itens com quantidade inferior ao estoque mínimo são destacados em vermelho e recebem o status "Abaixo do Mínimo"; a página inicial também exibe um aviso explicando esse comportamento.

* **Interface:** layout base reutilizável (`base.html`) com barra lateral de navegação (Início, Materiais, Movimentações, Usuários e Sair), sistema de notificações do Django e página inicial de boas-vindas.

* Dificuldades encontradas

Durante a implementação e a revisão do código, foram identificados os seguintes problemas técnicos, que constam como pendências a serem corrigidas:

* **Tela de Materiais indisponível:** a *view* `listar_materiais` renderiza o template `materiais/listar.html`, porém o arquivo existente no repositório se chama `listar2.html`. Como consequência, o acesso à rota `/materiais/` gera o erro `TemplateDoesNotExist` (HTTP 500). A correção consiste em renomear o arquivo ou ajustar o nome na *view*.

* **Template de Movimentações incorreto:** o arquivo `templates/movimentacoes/listar.html` é uma cópia da tela de materiais (título "Materiais" e laço sobre a variável `materiais`), enquanto a *view* envia a variável `movimentacoes`. A página carrega, mas exibe a mensagem "Nenhum material cadastrado" em vez do histórico.

* **Resíduos de texto no template inicial:** o arquivo `usuarios/index.html` contém marcações `[cite: 1]` copiadas de uma ferramenta de geração de texto, que aparecem na tela e devem ser removidas.

* **Arquivos estáticos de outro projeto:** `static/css/style.css` e `static/js/script.js` pertencem a um "Sistema de Gerenciamento de Tarefas" e não são utilizados pelo LEEPER (o `base.html` usa estilos próprios e Bootstrap por CDN, e a configuração `STATICFILES_DIRS` não está definida).

* **Controle de permissões:** o perfil Professor existe no modelo, mas ainda não é verificado nas *views*. Em teste realizado com um usuário de perfil Aluno, foi possível acessar a tela de cadastro e criar uma conta com perfil Professor, o que contraria o RNF03 e o caso de uso UC04.

* Evidências da implementação

As evidências consistem no código-fonte versionado no repositório https://github.com/Arthur3432/proojeto-leeper, nos modelos descritos acima e nas rotas implementadas:

| Rota | Função | Situação |
| :---- | :---- | :---- |
| `/` | Página inicial | Funcionando |
| `/usuarios/login/` e `/usuarios/logout/` | Entrada e saída do sistema | Funcionando |
| `/usuarios/` | Listagem de usuários | Funcionando |
| `/usuarios/cadastrar/` | Cadastro de usuário | Funcionando (sem restrição de perfil) |
| `/materiais/` | Listagem de materiais | Com erro (template não encontrado) |
| `/movimentacoes/` | Listagem de movimentações | Carrega, mas com template incorreto |
| `/admin/` | Painel administrativo | Funcionando |

*Inserir aqui os prints das telas de login, início, usuários e painel administrativo.*

8. # **RESULTADOS FINAIS** {#resultados-finais}

* Resultados obtidos

Ao final deste ciclo de desenvolvimento, o sistema entrega uma base funcional para o controle do inventário do LEEPER: autenticação de usuários, cadastro de usuários com perfis, modelagem completa dos dados de materiais e movimentações e identificação visual dos materiais abaixo do estoque mínimo. O grau de atendimento aos requisitos levantados é apresentado a seguir:

| Item | Descrição resumida | Situação | Observação |
| :---- | :---- | :---- | :---- |
| RF01 | Cadastro de materiais | Parcial | Possui nome, descrição, quantidade e estoque mínimo; o cadastro ocorre apenas pelo painel administrativo; os campos categoria e localização ainda não existem. |
| RF02 | Consulta por nome ou identificação | Não atendido | A tela de materiais apresenta somente a listagem completa e ainda está com erro. |
| RF03 | Registro de entradas e saídas | Parcial | O modelo e a listagem existem, mas não há tela de registro nem atualização automática da quantidade do material. |
| RF04 | Alerta de estoque mínimo | Parcial | Há destaque visual na listagem, mas não há alerta persistente destinado ao Professor (UC05). |
| RF05 | Cadastro de usuários com perfis | Atendido | Cadastro, listagem e perfis Aluno e Professor implementados; o botão "Editar" ainda não está ligado a nenhuma ação. |
| RNF01 | Usabilidade | Atendido | Interface simples, com navegação lateral e componentes padronizados do Bootstrap. |
| RNF02 | Disponibilidade via navegador | Parcial | Funciona em ambiente local de desenvolvimento; a implantação na rede do laboratório ainda não foi realizada. |
| RNF03 | Restrição de alterações a usuários autorizados | Parcial | Todas as telas exigem login, mas não há diferenciação de permissões entre Aluno e Professor. |
| RN02 e RN03 | Controle de sucata e de equipamentos permanentes | Não atendido | O modelo `Material` ainda não possui o campo de tipo (comum, sucata ou permanente). |

* Validação do projeto

Foram realizadas as seguintes verificações sobre a versão mais recente do repositório (commit `278a856`, de 06/11/2026):

* O comando `python manage.py check` não identificou problemas na configuração.

* O comando `makemigrations --check` confirmou que os modelos e as migrações estão sincronizados.

* Foi feito um teste das rotas com o cliente de testes do Django: o acesso sem autenticação é redirecionado ao login; as rotas `/`, `/usuarios/`, `/usuarios/cadastrar/` e `/movimentacoes/` respondem normalmente; a rota `/materiais/` retorna erro 500; e um usuário com perfil Aluno consegue cadastrar um usuário com perfil Professor.

* Os arquivos `tests.py` dos três módulos contêm apenas o modelo padrão do Django, ou seja, ainda não existem testes automatizados.

* Análise crítica

**Pontos fortes:** uso de um framework consolidado, que fornece autenticação, painel administrativo e proteção contra CSRF; modelo de dados bem estruturado, com integridade referencial protegida (`PROTECT`) para preservar o histórico; separação do código em módulos independentes; interface limpa e coerente com o público-alvo; e histórico de versões mantido em repositório no GitHub.

**Limitações do produto final:** o fluxo central do sistema (registrar uma movimentação e ter o estoque atualizado automaticamente) ainda não está concluído; não há busca de materiais, categoria, localização ou tipo de material; as permissões por perfil não são aplicadas; o alerta de estoque mínimo é apenas visual; o critério do alerta no código (quantidade *menor* que o mínimo) difere do descrito no UC05 (quantidade *igual ou inferior* ao mínimo); a configuração atual (`DEBUG = True` e `ALLOWED_HOSTS` vazio) é adequada apenas para desenvolvimento; e não há testes automatizados.

9. # **CONSIDERAÇÕES FINAIS** {#considerações-finais}

* Síntese do trabalho

O projeto partiu de um problema real: a dificuldade de organizar, localizar e controlar os componentes, equipamentos e sucatas do LEEPER. Como resposta, foram levantados requisitos junto ao professor responsável, elaborada a modelagem do sistema (casos de uso, classes e sequência), prototipadas as telas e iniciada a implementação de um sistema web em Django. O resultado atual comprova a viabilidade da solução proposta, com baixo custo e sem dependência de automação, e já oferece a estrutura de dados, a autenticação e a visualização do inventário. Permanecem em desenvolvimento as funcionalidades que dependem de regras mais elaboradas, como o registro de movimentações com atualização automática do estoque, a busca e o controle de permissões.

* Avaliação pedagógica

O desenvolvimento permitiu aplicar, de forma integrada, conteúdos da disciplina: levantamento de requisitos, modelagem em UML, prototipação, organização do trabalho com princípios do Scrum e do Kanban, uso de controle de versão com Git e GitHub e construção de uma aplicação web com arquitetura em camadas. A revisão do código também evidenciou a importância de testes e de verificação contínua entre o que foi planejado na documentação e o que foi de fato implementado.

* Encerramento

O sistema de controle do LEEPER encontra-se em estágio intermediário de desenvolvimento, com fundamentos sólidos e um conjunto claro de pendências já mapeadas. Com a conclusão das correções e das funcionalidades descritas a seguir, o projeto tem condições de atender plenamente aos requisitos levantados e de contribuir de forma concreta para a organização do laboratório.

10. # **FUTUROS TRABALHOS** {#futuros-trabalhos}

* Possíveis melhorias

**Correções prioritárias:** corrigir o nome do template de materiais, substituir o template de movimentações pelo conteúdo correto, remover os resíduos `[cite: 1]` e os arquivos estáticos que não pertencem ao projeto.

**Funcionalidades adicionais:**

* Tela de cadastro, edição e exclusão de materiais fora do painel administrativo, com os campos categoria, localização e tipo (comum, sucata ou permanente), conforme RF01, RN02 e RN03.

* Busca de materiais por nome ou identificação (RF02).

* Tela de registro de movimentações que atualize automaticamente a quantidade do material, dentro de uma transação, bloqueando saídas superiores ao saldo disponível e vinculando devoluções de equipamentos permanentes à retirada original (UC02 e RN03).

* Entidade de alerta persistente, visível ao Professor e sem duplicidade enquanto não resolvida (UC05), alinhando o critério ao descrito na documentação.

* Edição de usuários, ligando o botão já existente na listagem.

**Melhorias de interface:** filtros e ordenação nas tabelas, paginação, mensagens de confirmação após cada operação e relatórios com exportação em CSV ou PDF.

**Integrações futuras:** notificações por e-mail para materiais em estoque mínimo e, em uma fase posterior, leitura de QR Code ou código de barras para identificar itens.

* Evolução técnica

* Aplicar o controle de permissões por perfil nas *views* (por exemplo, restringindo cadastros e alterações ao Professor por meio do método `is_professor()`), atendendo ao RNF03.

* Criar testes automatizados para modelos, *views* e regras de negócio.

* Preparar a implantação na rede do laboratório: `DEBUG = False`, definição de `ALLOWED_HOSTS`, gerenciamento seguro da `SECRET_KEY` e servidor de aplicação adequado.

* Avaliar a migração do SQLite para um banco como PostgreSQL caso o volume de dados e de usuários cresça.

* Expansão do projeto

* Novos perfis de usuário, como técnico de laboratório e coordenador.

* Módulos de reserva de equipamentos e de manutenção.

* Extensão do sistema a outros laboratórios do campus.

* Integração com dispositivos de monitoramento automático (IoT), hoje fora do escopo por limitações de recursos.
