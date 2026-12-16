# Registro retrospectivo das etapas de desenvolvimento — IFCM Cuida

## 1. Identificação

- **Projeto:** IFCM Cuida
- **Integrante e responsável:** Alysson Daniel
- **Período de desenvolvimento:** outubro a dezembro de 2026
- **Modalidade de desenvolvimento:** individual
- **Quantidade, duração e datas das sprints:** não foram registradas/confirmadas.

## 2. Nota metodológica

Este documento foi elaborado retrospectivamente a partir das funcionalidades existentes no projeto, da documentação, do backlog e do histórico de commits do GitHub. As datas disponíveis foram recuperadas considerando todos os dias em que houve commits no repositório. O histórico consultado registra atividade em **30/10/2026, 10/12/2026, 12/12/2026 e 16/12/2026**.

Essas são datas comprovadas de commits, não necessariamente os únicos dias em que houve trabalho. Como não há registros de planejamento que confirmem a quantidade, a duração e os limites das sprints originais, as atividades abaixo continuam organizadas em **ciclos de trabalho retrospectivos**, sem apresentá-los como sprints oficiais. Os ciclos agrupam as entregas por assunto; as datas de commits servem como evidência cronológica, não como datas inventadas de início e término de cada ciclo.

## 3. Datas de atividade comprovadas pelo histórico do GitHub

| Data de commit | Atividades registradas no histórico |
|---|---|
| **30/10/2026** | Primeiro commit do repositório, marcando o início do histórico público do projeto. |
| **10/12/2026** | Commits de desenvolvimento e correção da aplicação, compatibilidade com a Vercel, configuração do PostgreSQL/Supabase, testes, integração contínua e documentação do PDS. |
| **12/12/2026** | Commits de integração e correção do Supabase Storage para fotografias, ajustes de acesso às solicitações arquivadas, execução/documentação de testes e atualização dos documentos de entrega. |
| **16/12/2026** | Commits do documento final consolidado e inclusão de seu link no README. |

**Fonte:** histórico de commits do repositório [A4726251/ppi-projeto](https://github.com/A4726251/ppi-projeto/commits/main). As datas acima correspondem aos dias com commits encontrados no histórico consultado. Elas não devem ser interpretadas como calendário completo de trabalho ou como datas oficiais de sprints.

## 4. Responsabilidade e divisão do trabalho

Como o projeto foi desenvolvido individualmente, não houve divisão de tarefas entre integrantes. O planejamento, a implementação, a configuração do banco de dados, a interface, os testes, a documentação e os ajustes foram de responsabilidade de **Alysson Daniel**.

| Responsável | Atividades |
|---|---|
| Alysson Daniel | Planejamento, organização do backlog, desenvolvimento do sistema, banco de dados, interface, autenticação, funcionalidades administrativas, testes, documentação e ajustes para execução/publicação. |

## 5. Registros retrospectivos dos ciclos de trabalho

### Ciclo de trabalho 1 — Estruturação da aplicação e persistência

**Planejamento:** estabelecer a estrutura inicial do projeto, preparar o ambiente de desenvolvimento e organizar a aplicação e sua persistência de dados.

**Responsável:** Alysson Daniel.

**Data:** não foi possível determinar um intervalo específico para este ciclo. O histórico registra o primeiro commit do repositório em **30/10/2026**, mas esse registro isolado não comprova a data de execução de todas as atividades descritas.

**Trabalho realizado, conforme a estrutura e a documentação do projeto:**
- Organização da aplicação utilizando Python e Flask.
- Estruturação das rotas, páginas e componentes da aplicação.
- Preparação da camada de persistência com banco de dados relacional e SQLAlchemy.
- Organização dos modelos necessários para usuários, categorias e solicitações.

**Resultado/entrega:** base da aplicação preparada para receber as funcionalidades do IFCM Cuida.

**Observação:** não há registro confiável da data de conclusão deste ciclo nem de sua correspondência com uma sprint original.

### Ciclo de trabalho 2 — Autenticação e gerenciamento de solicitações

**Planejamento:** implementar o fluxo principal de utilização, permitindo que os usuários acessem o sistema, registrem problemas e acompanhem as informações cadastradas.

**Responsável:** Alysson Daniel.

**Data:** não foi possível determinar um intervalo específico para este ciclo com os commits disponíveis; as funcionalidades estão documentadas no estado atual do projeto, mas não há evidência suficiente para atribuir datas de implementação a cada uma delas.

**Trabalho realizado, conforme as funcionalidades documentadas no projeto:**
- Implementação de cadastro, login e logout.
- Armazenamento de senhas com hash.
- Implementação do registro de solicitações com categoria, local, descrição e possibilidade de anexar fotografia.
- Criação de listagem, visualização de detalhes e filtros para consulta.
- Implementação do acompanhamento das solicitações e do histórico de atualizações.

**Resultado/entrega:** fluxo principal de registro e acompanhamento de problemas disponibilizado na aplicação.

**Observação:** as datas e a divisão dessas atividades entre sprints originais não estão documentadas.

### Ciclo de trabalho 3 — Administração, permissões e testes

**Planejamento:** concluir os recursos administrativos, proteger operações conforme o perfil de acesso e verificar o funcionamento dos principais fluxos.

**Responsável:** Alysson Daniel.

**Datas com evidências relacionadas:** **09/12/2026 a 11/12/2026**, período em que o histórico registra commits de testes e integração contínua, cadastro automático de categorias e regra de acesso às solicitações arquivadas. Essas datas indicam os registros encontrados, não necessariamente o início do desenvolvimento de cada funcionalidade.

**Trabalho realizado, conforme as funcionalidades e evidências documentadas:**
- Implementação da área administrativa para acompanhamento das solicitações.
- Recursos de alteração de status e prioridade e gerenciamento de categorias.
- Restrição de funcionalidades administrativas a usuários autorizados.
- Regra de visibilidade para solicitações arquivadas: ocultas para usuários comuns e disponíveis para administradores.
- Preparação e execução de testes automatizados dos fluxos do sistema.

**Resultado/entrega:** funcionalidades administrativas e regras de acesso documentadas. A documentação do projeto registra uma execução com **22 testes aprovados**, além de execução automática aprovada no GitHub Actions.

**Evidência de testes:** [execução do GitHub Actions](https://github.com/A4726251/ppi-projeto/actions/runs/48455049356).

### Ciclo de trabalho 4 — Ajustes de implantação, armazenamento e documentação

**Planejamento:** preparar a aplicação para execução em ambiente de hospedagem, corrigir problemas encontrados na configuração e finalizar os materiais de entrega.

**Responsável:** Alysson Daniel.

**Datas com evidências relacionadas:** **09/12/2026 a 11/12/2026**, período em que foram registrados ajustes de conexão com o PostgreSQL/Supabase, compatibilidade com a Vercel e integração/correções do Supabase Storage. A documentação e a apresentação também receberam atualizações em **12/12/2026**.

**Trabalho realizado, com evidências no histórico recente do GitHub:**
- Ajustes de compatibilidade da aplicação com a Vercel e configuração do ambiente.
- Configuração da conexão com o PostgreSQL do Supabase por meio do pooler e do driver Psycopg.
- Integração do envio e da visualização de fotografias com o Supabase Storage.
- Correções na URL do Supabase e na geração/visualização dos links das imagens.
- Ajuste da regra de acesso às solicitações arquivadas.
- Atualização do README e preparação da documentação e do roteiro de apresentação.

**Resultado/entrega:** ajustes de implantação e armazenamento registrados no repositório, além da documentação de apoio à apresentação.

**Evidências de commits:**
- [Integração das fotografias ao Supabase Storage](https://github.com/A4726251/ppi-projeto/commit/a600545d98aba6d5688b0a5d97e3d6cf763e66af).
- [Correção da visualização das fotografias](https://github.com/A4726251/ppi-projeto/commit/53d859d2a082c877f4737437b97f36cf62cd14b5).
- [Regra de acesso às solicitações arquivadas](https://github.com/A4726251/ppi-projeto/commit/4aea16cb912ded09e5b37ae323549066c95a89e6).
- [Normalização da URL do Supabase](https://github.com/A4726251/ppi-projeto/commit/53862efa0efd46b5832fd00f43847b180f2ff4b9).
- [Atualização do roteiro de apresentação](https://github.com/A4726251/ppi-projeto/commit/690c1b52407cf291a738fec04b11f0d57004186c).

## 6. Acompanhamento do planejamento

O backlog do projeto reúne as principais entregas funcionais. O quadro GitHub Projects é utilizado para visualizar o andamento das tarefas nas colunas **A Fazer**, **Em Andamento**, **Em Teste** e **Concluído**.

- **Backlog:** [docs/pds/backlog.md](./backlog.md)
- **Quadro GitHub Projects:** https://github.com/users/A4726251/projects/1
- **Repositório:** https://github.com/A4726251/ppi-projeto

O estado atual de cada cartão deve ser conferido diretamente no quadro. Este documento não atribui estados individuais que não tenham sido verificados.

## 7. Considerações finais

O IFCM Cuida foi desenvolvido por um único integrante, que concentrou as atividades de planejamento, implementação, testes e documentação. Para este registro, o trabalho foi organizado em quatro ciclos retrospectivos que agrupam as principais frentes de desenvolvimento.

As datas, a duração e a quantidade das sprints originais não foram recuperadas. Por esse motivo, não foram criadas datas fictícias nem atribuídos períodos específicos às etapas. As datas de commits recuperadas estão registradas na seção 3 e devem ser usadas como evidência dos dias com atividade versionada. Elas não comprovam, isoladamente, a divisão real das sprints.
