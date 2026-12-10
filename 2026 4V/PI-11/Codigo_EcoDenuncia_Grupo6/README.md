# EcoDenúncia — Denúncia e Gestão de Resíduos Urbanos

Protótipo acadêmico do Grupo 6, referente a São Gonçalo do Amarante/RN.
O site permite registrar pontos de descarte irregular de lixo e acompanhar a situação de cada denúncia.

## Tecnologias
- HTML, CSS e JavaScript (sem framework).
- [Supabase](https://supabase.com): banco de dados e armazenamento das fotos na nuvem.

## Arquivos
| Arquivo | O que faz |
|---|---|
| `index.html` | Estrutura da página: apresentação, formulário, lista, calendário e painel. |
| `style.css` | Visual do site, dividido em seções numeradas, com ajustes para celular. |
| `app.js` | Comunicação com o Supabase e funcionamento da página. |
| `pessoas.sql` | Cria a tabela privada de pessoas e a função de envio. |
| `minhas_denuncias.sql` | Funções para a pessoa consultar e excluir as próprias denúncias. |

## Funcionalidades
- Identificação de quem denuncia (nome, CPF e celular), sem precisar de login.
- "Minhas denúncias": consulta e exclusão usando CPF e celular.
- Preenchimento do endereço pela localização (OpenStreetMap).
- Cadastro de denúncia com título, tipo de resíduo, endereço, bairro, data e descrição.
- Foto opcional (até 1,2 MB).
- Localização opcional pelo navegador. As coordenadas são salvas no banco, mas não aparecem na tela.
- Lista com busca (título, bairro, endereço ou tipo) e filtro por status.
- Indicadores: registradas, em aberto (recebidas + em análise) e resolvidas.
- Área administrativa para ver o resumo, mudar o status e excluir denúncias.
- Calendário de coleta (dados de exemplo).
- Rodapé com contatos de exemplo, links rápidos e aviso sobre o uso dos dados.

## Dados pessoais
Antes de usar, rode o arquivo `pessoas.sql` uma vez no Supabase (**SQL Editor → New query → Run**).

- A tabela `pessoas` guarda nome, CPF e celular. O site não consegue ler essa tabela.
- A coluna `reports.pessoa_id` liga cada denúncia a uma pessoa. O CPF não se repete.
- O envio passa pela função `criar_denuncia`.
- Para ver quem enviou cada denúncia, abra `denuncias_com_pessoas` no Table Editor ou rode:
  `select * from denuncias_com_pessoas order by created_at desc;`
- Para apagar os dados de uma pessoa, exclua primeiro as denúncias dela e depois a linha em `pessoas`.

## Minhas denúncias
Rode o arquivo `minhas_denuncias.sql` uma vez no Supabase, depois do `pessoas.sql`.
Ele cria duas funções: `minhas_denuncias` (consulta) e `excluir_minha_denuncia`.

## Endereço automático
Ao permitir a localização, o site envia as coordenadas ao [Nominatim](https://nominatim.openstreetmap.org), do OpenStreetMap, e preenche os campos que estiverem vazios.
O serviço é gratuito, mas tem [regras de uso](https://operations.osmfoundation.org/policies/nominatim/) (no máximo 1 pedido por segundo e crédito ao OpenStreetMap).

## Como executar
1. Coloque os três arquivos (`index.html`, `style.css` e `app.js`) na mesma pasta.
2. Abra a pasta no VS Code e use a extensão **Live Server** (ou outro servidor local).
3. É necessário ter internet, porque os dados ficam no Supabase.

Abrir o `index.html` direto pelo arquivo pode impedir a geolocalização em alguns navegadores.

Área administrativa (demonstração): usuário `admin`, senha `admin123`.

## Banco de dados (Supabase)
A URL do projeto e a chave pública ficam no começo do `app.js`.

**Tabela `reports`**

| Coluna | Conteúdo |
|---|---|
| `id` | Identificador da denúncia (gerado pelo banco) |
| `created_at` | Data e hora do registro (gerada pelo banco) |
| `title` | Título |
| `category` | Tipo de resíduo |
| `location` | Endereço ou ponto de referência |
| `neighborhood` | Bairro |
| `date_observed` | Data em que o problema foi visto (pode ficar vazia) |
| `description` | Descrição |
| `latitude`, `longitude` | Coordenadas (precisam aceitar valor vazio / *nullable*) |
| `photo_url` | Endereço da foto |
| `status` | `Recebida`, `Em análise` ou `Resolvida` |
| `pessoa_id` | Quem enviou (liga com a tabela `pessoas`) |

**Storage:** bucket público chamado `report-photos`.

**Permissões (RLS):** para todas as funções funcionarem, o site precisa conseguir ler, inserir, atualizar e excluir na tabela, além de enviar arquivos ao bucket.

## Como testar
0. Use dados pessoais fictícios, por exemplo o CPF `529.982.247-25`.
1. Cadastre uma denúncia **sem** foto e sem localização.
2. Cadastre outra **com** foto e localização.
3. Confira se as duas aparecem em "Denúncias recentes".
4. Teste a busca e o filtro de status.
5. No painel, mude uma denúncia para "Resolvida" e confira os indicadores.
6. Exclua um registro de teste.
7. Recarregue a página e confira se os dados continuam lá.

## Limitações
Este é um protótipo e **não está pronto para uso real**:
- O login do administrador é conferido no próprio JavaScript, então qualquer pessoa consegue ver a senha.
- Se as permissões do Supabase liberam atualizar e excluir com a chave pública, qualquer pessoa pode alterar ou apagar denúncias, mesmo sem o login. Para corrigir, é preciso usar o Supabase Auth e regras RLS que permitam essas ações só ao administrador.
- As coordenadas não aparecem na tela, mas continuam salvas no banco.
- Excluir uma denúncia não apaga a foto do Storage.
- O calendário de coleta tem exemplos fictícios, que não são dados oficiais.
- Quem souber o CPF e o celular de uma pessoa consegue ver e excluir as denúncias dela. Não há limite de tentativas.
- O endereço sugerido pode estar errado ou incompleto e precisa ser conferido.
- Sem login, não dá para confirmar que o CPF é de quem está enviando. O site só confere se o número é válido.
- Se o CPF já estiver cadastrado, o nome e o celular antigos são mantidos.
- Dados pessoais seguem a LGPD: nos testes, use dados fictícios.

## Próximos passos
1. Login de administrador com Supabase Auth.
2. Ajustar as regras RLS.
3. Substituir o calendário por dados oficiais.
