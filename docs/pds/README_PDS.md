# PDS — Projeto de Desenvolvimento de Software | IFCM Cuida

## 1. Identificação

- **Projeto:** IFCM Cuida
- **Integrante e responsável:** Alysson Daniel
- **Modalidade:** desenvolvimento individual
- **Período informado:** outubro a dezembro de 2026
- **Repositório:** https://github.com/A4726251/ppi-projeto
- **Quadro de acompanhamento:** https://github.com/users/A4726251/projects/1
- **Aplicação para demonstração:** https://ifcmcuida.vercel.app

Este documento reúne o planejamento, o backlog, o processo de desenvolvimento, as contribuições individuais e as evidências de testes do PDS.

## 2. Contexto e objetivo

O IFCM Cuida é uma aplicação web para registrar e acompanhar problemas de infraestrutura e manutenção escolar. A proposta é centralizar as solicitações feitas por alunos, professores e funcionários, permitindo que os gestores acompanhem e organizem os atendimentos.

O sistema permite registrar ocorrências com título, descrição, categoria, localização e fotografia opcional. Também oferece consulta, filtros, histórico de atualizações e ferramentas administrativas para gerenciar status, prioridade e categorias.

## 3. Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python e Flask | Back-end, rotas e regras da aplicação. |
| HTML, CSS, Bootstrap e Jinja | Construção das páginas e interface. |
| SQLAlchemy | Mapeamento e comunicação com o banco de dados. |
| SQLite | Persistência no ambiente local. |
| PostgreSQL e Supabase | Banco de dados no ambiente publicado. |
| Supabase Storage | Armazenamento das fotografias no ambiente publicado. |
| Vercel | Hospedagem da aplicação web. |
| Pytest | Execução dos testes automatizados. |
| GitHub e GitHub Projects | Versionamento, documentação e acompanhamento das tarefas. |
| GitHub Actions | Execução automatizada dos testes. |

## 4. Organização do trabalho e metodologia

O desenvolvimento foi realizado individualmente por Alysson Daniel. As tarefas foram organizadas por prioridade e acompanhadas no GitHub Projects. O quadro foi estruturado com as colunas:

1. **A Fazer** — tarefas ainda não iniciadas.
2. **Em Andamento** — tarefas em desenvolvimento.
3. **Em Teste** — tarefas implementadas que estão sendo verificadas.
4. **Concluído** — tarefas que atendem aos critérios de aceite.

O backlog abaixo apresenta as principais entregas funcionais, seus critérios de aceite e prioridades. O estado atual de cada cartão deve ser conferido diretamente no quadro do GitHub Projects.

### 4.1 Backlog priorizado

| Prioridade | Tarefa | Descrição e critérios de aceite |
|---|---|---|
| Alta | Configurar aplicação e banco | Preparar a aplicação Flask e a persistência relacional; a aplicação deve iniciar conforme o README, criar as tabelas e manter os registros. |
| Alta | Implementar contas e acesso | Implementar cadastro, login, logout e perfis; senhas armazenadas com hash e páginas administrativas restritas. |
| Alta | Registrar solicitações | Permitir o envio de categoria, local, descrição e fotografia opcional; dados válidos devem ser salvos e campos inválidos rejeitados. |
| Alta | Acompanhar solicitações | Disponibilizar listagem, detalhes, filtros e histórico; filtros devem funcionar e as alterações devem ficar registradas. |
| Média | Administrar categorias | Permitir que administradores criem e desativem categorias; usuários comuns não podem acessar essas operações. |
| Alta | Testar fluxos do sistema | Criar e executar testes automatizados para autenticação, solicitações, permissões, persistência e administração. |
| Média | Finalizar documentação e entrega | Organizar README, quadro, evidências de testes, documentação do PDS e roteiro de apresentação. |

**Critérios gerais de conclusão:** a funcionalidade deve estar implementada, atender aos critérios de aceite e ter sua verificação registrada. Os estados individuais devem refletir o quadro real, sem atribuir conclusões não verificadas.

## 5. Registro retrospectivo do desenvolvimento

### 5.1 Nota sobre datas e sprints

O período informado para o desenvolvimento é outubro a dezembro de 2026. A quantidade, a duração e as datas de início e término das sprints originais não foram recuperadas. Por isso, este documento não inventa sprints nem atribui datas não comprovadas às atividades.

As atividades estão agrupadas em ciclos retrospectivos por tema, com base nas funcionalidades do projeto, na documentação e nos registros disponíveis. Os dias abaixo são datas de commits encontrados no histórico do GitHub; não representam necessariamente todos os dias de trabalho.

### 5.2 Datas comprovadas no histórico de commits

| Data registrada | Evidência geral |
|---|---|
| **30/10/2026** | Primeiro commit do repositório, marcando o início do histórico público do projeto. |
| **10/12/2026** | Commits relacionados à documentação do PDS, testes, integração contínua, configuração do PostgreSQL/Supabase e compatibilidade com a Vercel. |
| **12/12/2026** | Commits relacionados ao Supabase Storage para fotografias, acesso às solicitações arquivadas, testes e documentos de entrega. |
| **16/12/2026** | Commit do documento final consolidado e inclusão de seu link no README. |

Fonte: [histórico de commits do repositório](https://github.com/A4726251/ppi-projeto/commits/main).

### 5.3 Ciclos retrospectivos de trabalho

#### Ciclo 1 — Estruturação da aplicação e persistência

**Planejamento:** estabelecer a estrutura inicial do projeto, preparar o ambiente e organizar a aplicação e sua persistência.

**Atividades registradas no projeto:**
- Organização da aplicação utilizando Python e Flask.
- Estruturação de rotas, páginas e componentes.
- Preparação da camada de persistência com banco relacional e SQLAlchemy.
- Organização dos modelos de usuários, categorias e solicitações.

**Resultado:** base da aplicação preparada para receber as funcionalidades do IFCM Cuida.

**Data específica de conclusão:** não recuperada. O primeiro commit disponível é de 30/10/2026, mas não comprova sozinho a data de execução de todas as atividades.

#### Ciclo 2 — Autenticação e gerenciamento de solicitações

**Planejamento:** implementar o fluxo principal de utilização, permitindo acesso ao sistema, registro de problemas e acompanhamento das informações.

**Atividades registradas no projeto:**
- Implementação de cadastro, login e logout.
- Armazenamento de senhas com hash.
- Registro de solicitações com categoria, local, descrição e fotografia opcional.
- Listagem, detalhes e filtros de consulta.
- Acompanhamento das solicitações e histórico de atualizações.

**Resultado:** fluxo principal de registro e acompanhamento de problemas disponibilizado na aplicação.

**Datas específicas:** não recuperadas para cada funcionalidade.

#### Ciclo 3 — Administração, permissões e testes

**Planejamento:** concluir os recursos administrativos, proteger operações conforme o perfil de acesso e verificar os principais fluxos.

**Atividades registradas no projeto:**
- Implementação da área administrativa.
- Alteração de status e prioridade das solicitações.
- Gerenciamento de categorias.
- Restrição de funções administrativas a usuários autorizados.
- Regra de visibilidade das solicitações arquivadas: ocultas para usuários comuns e disponíveis para administradores.
- Preparação e execução de testes automatizados.

**Resultado:** funcionalidades administrativas e regras de acesso implementadas; execução registrada com 22 testes aprovados.

**Evidência de integração contínua:** [execução do GitHub Actions](https://github.com/A4726251/ppi-projeto/actions/runs/48455049356).

#### Ciclo 4 — Ajustes de ambiente, armazenamento e documentação

**Planejamento:** ajustar a aplicação para o ambiente de hospedagem, corrigir configurações e finalizar os materiais de entrega.

**Atividades registradas no histórico:**
- Ajustes de compatibilidade da aplicação com a Vercel.
- Configuração da conexão com PostgreSQL/Supabase.
- Integração do envio e da visualização de fotografias com Supabase Storage.
- Correções na URL do Supabase e na geração/visualização dos links das imagens.
- Ajuste da regra de acesso às solicitações arquivadas.
- Atualização do README, da documentação e do roteiro de apresentação.

**Resultado:** ajustes de ambiente e armazenamento registrados no repositório, além dos documentos de apoio à entrega.

**Evidências de commits:**
- [Integração das fotografias ao Supabase Storage](https://github.com/A4726251/ppi-projeto/commit/a600545d98aba6d5688b0a5d97e3d6cf763e66af).
- [Correção da visualização das fotografias](https://github.com/A4726251/ppi-projeto/commit/53d859d2a082c877f4737437b97f36cf62cd14b5).
- [Regra de acesso às solicitações arquivadas](https://github.com/A4726251/ppi-projeto/commit/4aea16cb912ded09e5b37ae323549066c95a89e6).
- [Normalização da URL do Supabase](https://github.com/A4726251/ppi-projeto/commit/53862efa0efd46b5832fd00f43847b180f2ff4b9).
- [Atualização do roteiro de apresentação](https://github.com/A4726251/ppi-projeto/commit/690c1b52407cf291a738fec04b11f0d57004186c).

## 6. Contribuição individual

Alysson Daniel foi o único integrante e realizou as atividades de planejamento, implementação, testes e documentação. Não houve divisão de tarefas entre integrantes.

| Área | Atividades realizadas |
|---|---|
| Planejamento | Organização das funcionalidades, prioridades e tarefas no backlog e no GitHub Projects. |
| Estrutura e back-end | Desenvolvimento da aplicação Python/Flask, rotas e regras de funcionamento. |
| Autenticação e segurança | Cadastro, login, logout, hash de senhas e controle de acesso por perfil. |
| Banco de dados | Modelagem e integração com SQLAlchemy, SQLite local e PostgreSQL no ambiente publicado. |
| Funcionalidades principais | Registro, listagem, filtros, detalhes e histórico das solicitações. |
| Administração | Gestão de solicitações, status, prioridade e categorias. |
| Fotografias | Envio de imagens e integração com Supabase Storage no ambiente publicado. |
| Testes | Criação e execução dos testes automatizados. |
| Documentação | Atualização do README, backlog, registros do PDS, evidências de testes e roteiro de apresentação. |
| Ajustes de execução | Correções de configuração e compatibilidade para execução local e ambiente publicado. |

## 7. Testes e evidências

### 7.1 Como executar

Na pasta principal do projeto, instale as dependências:

```bash
pip install -r requirements.txt
```

Execute os testes com detalhes:

```bash
python -m pytest -v
```

Ou utilize a saída resumida:

```bash
python -m pytest -q
```

### 7.2 Resultado registrado

- **Data da execução documentada:** 12/12/2026.
- **Responsável:** Alysson Daniel.
- **Arquivo de testes:** `tests/test_system.py`.
- **Comando detalhado:** `python -m pytest -v`.
- **Testes executados:** 22.
- **Testes aprovados:** 22.
- **Falhas:** 0.
- **Ignorados:** 0.
- **Tempo da execução resumida registrada:** 10,16 segundos.
- **Avisos:** 7 warnings de depreciação do WTForms; não impediram a aprovação dos testes.
- **Commit exato associado à execução local:** não identificado nas evidências disponíveis.

### 7.3 Matriz de cobertura

| Fluxo | Testes cobertos | Quantidade aprovada |
|---|---|---:|
| Página inicial e acesso | Redirecionamento de usuário não autenticado e disponibilidade da página de login. | 2 |
| Cadastro e validação | Criação de usuário com hash, senhas divergentes e e-mail duplicado. | 3 |
| Login e logout | Credenciais válidas, senha inválida e encerramento da sessão. | 3 |
| Permissões | Autenticação obrigatória e restrições para usuários comuns. | 4 |
| Registro de solicitação | Abertura do formulário e persistência da solicitação e histórico inicial. | 2 |
| Validação de solicitação | Campos inválidos e categoria inativa. | 2 |
| Envio de imagem | Criação de solicitação com fotografia. | 1 |
| Filtros e listagem | Filtros por categoria, status e local. | 1 |
| Detalhes | Resposta para solicitação inexistente. | 1 |
| Histórico e atualização | Atualização administrativa e criação de histórico. | 1 |
| Categorias | Criação e desativação de categoria pelo administrador. | 2 |
| **Total** |  | **22** |

A execução do GitHub Actions também foi registrada como concluída com sucesso: [consultar execução](https://github.com/A4726251/ppi-projeto/actions/runs/48455049356).

## 8. Links e materiais do projeto

- **Código-fonte:** https://github.com/A4726251/ppi-projeto
- **GitHub Projects:** https://github.com/users/A4726251/projects/1
- **Aplicação para demonstração:** https://ifcmcuida.vercel.app
- **Histórico de commits:** https://github.com/A4726251/ppi-projeto/commits/main
- **Execução do GitHub Actions:** https://github.com/A4726251/ppi-projeto/actions/runs/48455049356
- **Documento final de entrega:** [docs/entrega-final.md](../entrega-final.md)
- **Roteiro de apresentação:** [apresentacao-final.md](./apresentacao-final.md)

## 9. Considerações finais

O IFCM Cuida foi desenvolvido individualmente por Alysson Daniel durante o período informado de outubro a dezembro de 2026. O trabalho envolveu planejamento, desenvolvimento da aplicação, persistência de dados, autenticação, funcionalidades administrativas, testes e documentação.

A documentação registra 22 testes aprovados e apresenta evidências do histórico de desenvolvimento e do acompanhamento das tarefas. Como a quantidade e as datas das sprints originais não foram recuperadas, o desenvolvimento foi organizado em ciclos retrospectivos, sem criar informações não confirmadas.
