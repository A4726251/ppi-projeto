# IFCM Cuida

Sistema web para registrar e acompanhar problemas de infraestrutura e manutenção escolar. Alunos, professores e funcionários podem abrir solicitações com descrição, local, categoria e foto; gestores atualizam prioridade, status e histórico.

## Aplicação publicada

A aplicação também está disponível para demonstração pela internet:

**[Acessar o IFCM Cuida](https://ifcmcuida.vercel.app)**

- Hospedagem da aplicação: Vercel.
- Banco de dados: PostgreSQL hospedado no Supabase.
- Fotos: Supabase Storage, no bucket privado `ifcm-cuida-fotos`.
- A conexão com o banco é configurada na Vercel pela variável `DATABASE_URL`.
- A chave de sessão é configurada pela variável `SECRET_KEY`.
- O armazenamento de fotos usa `SUPABASE_URL` e `SUPABASE_SERVICE_ROLE_KEY`, cadastradas somente no ambiente da Vercel.
- Não coloque chaves de serviço, senhas de banco ou URLs de conexão com credenciais neste README ou no repositório.

### Contas de demonstração da aplicação publicada

Utilize as contas abaixo para testar os dois perfis diretamente em https://ifcmcuida.vercel.app:

| Perfil | E-mail | Senha |
|---|---|---|
| Administrador | alysson1994@gmail.com | alyyy677821 |
| Usuário comum | alyssondaniel666@gmail.com | alyyy677821 |

A conta administrativa permite verificar o painel de gestão, a atualização de status e prioridade e o gerenciamento de categorias. A conta comum permite testar o registro e o acompanhamento de ocorrências.

**Atenção:** estas são credenciais públicas, criadas exclusivamente para demonstração acadêmica. Não reutilize essa senha em contas pessoais ou em outros serviços.

## Funcionalidades

- Cadastro, login e logout. Senhas são armazenadas com hash seguro.
- Registro de problemas com categoria, local e foto opcional.
- Listagem e filtros por categoria, status e local.
- Página de detalhes com histórico de atualizações.
- Painel restrito a gestores para acompanhar solicitações e administrar categorias.
- Banco relacional SQLite no ambiente local e PostgreSQL no ambiente publicado.
- Fotos armazenadas localmente durante o desenvolvimento e no Supabase Storage na aplicação publicada.
- Interface responsiva com Bootstrap.

## Requisitos

- Python 3.10 ou superior
- pip

## Instalação e execução local (Windows PowerShell)

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python -m flask --app run.py init-db
python -m flask --app run.py seed-demo
python -m flask --app run.py run --debug
```

Abra `http://127.0.0.1:5000`.

O SQLite é criado em `instance/ifcm.db`; fotos ficam em `app/static/uploads/`. Para outro banco compatível com SQLAlchemy, configure `DATABASE_URL`. Configure também `SECRET_KEY` com um valor aleatório se for disponibilizar o sistema em outro ambiente.

### Contas locais de demonstração

Execute `seed-demo` somente em ambiente local:

| Perfil | E-mail | Senha |
|---|---|---|
| Gestor | admin@ifcm.edu.br | Admin123! |
| Aluno | aluno@ifcm.edu.br | Aluno123! |

O comando também cria categorias iniciais. **Não execute esse seed em ambiente público:** as credenciais são públicas e servem apenas para demonstração local.

## Testes de sistema

Os testes exercitam formulários, autenticação, autorização, filtros, persistência, histórico, categorias e envio de imagens usando um banco temporário:

```powershell
python -m pytest -q
```

A execução local detalhada registrada em 12/12/2026 apresentou **22 testes aprovados**. Consulte o [documento consolidado do PDS](docs/pds/README_PDS.md), que reúne a matriz de cobertura e o registro da execução. Os 7 avisos exibidos são avisos de depreciação do WTForms, não falhas.

### Integração contínua

O GitHub Actions executa automaticamente `python -m pytest -q` em atualizações da branch `main` e em pull requests direcionados a ela. A execução do fluxo **Testes de sistema** foi concluída com sucesso: [ver execução no GitHub Actions](https://github.com/A4726251/ppi-projeto/actions/runs/48455049356).

## Modelo de dados

- **Usuário** (`User`): nome, e-mail, hash de senha e perfil.
- **Categoria** (`Category`): nome, descrição e estado ativo/inativo.
- **Solicitação** (`Report`): título, descrição, local, status, prioridade, data, imagem, autor e categoria.
- **Histórico** (`ReportHistory`): solicitação, responsável pela atualização, status, observação e data.

Um usuário pode registrar várias solicitações; cada solicitação pertence a uma categoria e possui entradas de histórico. Categorias usadas podem ser desativadas sem perder as solicitações associadas.

## Backlog e processo de desenvolvimento

O quadro de acompanhamento individual está no [GitHub Projects — Projeto 1](https://github.com/users/A4726251/projects/1). Organize as tarefas por prioridade e etapa de desenvolvimento, registre o responsável (Alysson Daniel) e mantenha as evidências atualizadas. Ao mover uma tarefa para **Em Teste**, registre a execução e o resultado da verificação; mova para **Concluído** somente após atender aos critérios de aceite.

O histórico de commits permite identificar os seguintes **marcos de atividade**. As datas abaixo são datas de commits registrados no GitHub; elas não comprovam, por si só, o início e o término de sprints formais.

| Data registrada no GitHub | Atividade evidenciada |
|---|---|
| **30/10/2026** | Primeiro commit do repositório, marcando o início do histórico público do projeto. |
| **10/12/2026** | Concentração de commits relacionados à documentação do PDS, testes e integração contínua, configuração do PostgreSQL/Supabase e compatibilidade com a Vercel. |
| **12/12/2026** | Integração e correções do Supabase Storage para fotografias, regra de acesso às solicitações arquivadas e finalização dos registros e documentos do PDS. |
| **16/12/2026** | Consolidação do documento final de entrega e inclusão do link no README. |

Essas datas correspondem aos dias em que há commits registrados no histórico do GitHub: [consultar histórico completo](https://github.com/A4726251/ppi-projeto/commits/main). Elas comprovam atividade versionada nessas datas, mas não necessariamente todos os dias de trabalho. As etapas foram organizadas retrospectivamente, e não como datas oficiais de sprints, pois o histórico disponível não registra os períodos completos de planejamento e execução de cada sprint. Consulte o **[documento consolidado do PDS](docs/pds/README_PDS.md)** para ver o backlog, os ciclos retrospectivos, as contribuições e as evidências de testes.

| Prioridade | Tarefa | Descrição | Critérios de aceite |
|---|---|---|---|
| Alta | Configurar aplicação e banco | Criar a aplicação Flask, persistência relacional e configuração local. | O projeto inicia conforme o README; as tabelas são criadas e os registros persistem após reiniciar. |
| Alta | Implementar contas e acesso | Criar cadastro, login, logout e perfis de usuário e gestor. | Cadastro válido funciona; senhas não ficam em texto puro; páginas de gestão respondem 403 para usuários comuns. |
| Alta | Registrar solicitações | Criar formulários de problema com categoria, local e foto opcional. | Usuário autenticado envia dados válidos; a solicitação aparece nos detalhes e continua salva após reiniciar. Campos inválidos mostram mensagens e não criam registros. |
| Alta | Acompanhar solicitações | Exibir listagem, detalhes, filtros e histórico. | Filtros de categoria, status e local combinam corretamente; detalhes inexistentes retornam 404; mudanças ficam no histórico. |
| Média | Administrar categorias | Permitir que gestores cadastrem, editem e desativem categorias. | Gestor consegue manter categorias; usuários comuns recebem 403; categorias inativas não podem ser usadas em novas solicitações. |
| Alta | Testar fluxos do sistema | Implementar testes de sistema para autenticação, solicitações e gestão. | `pytest -q` executa pelo menos 16 testes sem falhas; os testes cobrem validações, permissões e persistência. |
| Média | Finalizar apresentação e registros | Atualizar documentação, quadro, evidências e contribuição individual. | README permite configurar e testar; quadro e sprint refletem o trabalho real; cada integrante registra sua contribuição. |

### Kanban do projeto

O GitHub Project deve conter exatamente estas colunas:

1. **A Fazer** — tarefas priorizadas que ainda não começaram.
2. **Em Andamento** — tarefas em desenvolvimento.
3. **Em Teste** — tarefas implementadas que estão passando por verificação; registre o teste realizado e sua evidência, mesmo quando o desenvolvimento e a verificação forem feitos pelo mesmo integrante.
4. **Concluído** — tarefas que atendem aos critérios de aceite.

Em cada cartão, registre etapa de desenvolvimento (quando identificável), responsável, descrição, critérios de aceite, estado e evidência. Mantenha o quadro atualizado no [GitHub Projects](https://github.com/users/A4726251/projects/1).

## Implantação e configuração

A aplicação publicada executa na Vercel, utiliza PostgreSQL do Supabase e armazena as imagens no Supabase Storage. Cadastre as variáveis abaixo em **Vercel → Project → Settings → Environment Variables**, para Production e Preview:

| Variável | Finalidade |
|---|---|
| `DATABASE_URL` | URL de conexão PostgreSQL do Supabase. |
| `SECRET_KEY` | Chave secreta de sessão do Flask. |
| `SUPABASE_URL` | URL do projeto Supabase. |
| `SUPABASE_SERVICE_ROLE_KEY` | Chave secreta usada somente no servidor para enviar arquivos ao Storage. |

O bucket `ifcm-cuida-fotos` deve existir no Supabase Storage e permanecer privado. A aplicação gera URLs assinadas temporárias para exibir imagens somente a usuários autenticados. A chave `SUPABASE_SERVICE_ROLE_KEY` tem acesso privilegiado e não deve ser exposta no navegador, no repositório ou em mensagens.

No ambiente local, sem as variáveis do Storage, as fotos continuam sendo gravadas em `app/static/uploads/`. Na Vercel, as imagens são enviadas ao bucket persistente, em vez de depender do diretório temporário `/tmp`.

Outros cuidados antes de uso institucional:

- A implementação é um MVP acadêmico; não substitui canais oficiais de emergência.
- Os relatos ficam visíveis aos usuários autenticados da comunidade escolar.
- Para uso real, definir política de retenção, privacidade, backup, recuperação de senha e revisão institucional dos perfis de gestor.
- Os registros individuais e as datas das sprints devem refletir o histórico real do desenvolvimento individual.

## Documento final de entrega

O documento consolidado com os links obrigatórios para avaliação e a comparação entre funcionalidades planejadas e implementadas está em [docs/entrega-final.md](docs/entrega-final.md).

## Apresentação final e entrega

O roteiro completo para a apresentação de 7 minutos, com demonstração das funcionalidades e checklist, está em [docs/pds/apresentacao-final.md](docs/pds/apresentacao-final.md).

Links para a avaliação:

- **Aplicação na nuvem:** https://ifcmcuida.vercel.app
- **Repositório:** https://github.com/A4726251/ppi-projeto
- **GitHub Projects:** https://github.com/users/A4726251/projects/1
- **Etapas retrospectivas do desenvolvimento:** [abrir documento](docs/pds/registro-retrospectivo-desenvolvimento.md)

### Acesso do professor

O usuário GitHub `@leosilva` possui permissão de leitura neste repositório, permitindo visualizar o código e os documentos. O acesso ao GitHub Projects é separado do acesso ao repositório e deve ser conferido nas configurações do próprio quadro: abra o projeto, acesse o menu de configurações/gerenciamento de acesso e adicione `@leosilva` com a permissão solicitada pela disciplina. Não considere essa etapa concluída até confirmar que o professor consegue abrir o quadro.

## Escopo de entrega

A publicação em hospedagem externa foi realizada como etapa adicional para permitir a demonstração e os testes pela internet. A demonstração também pode ser feita localmente, seguindo as instruções deste README.
