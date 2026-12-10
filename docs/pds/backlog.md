# Backlog priorizado — IFCM Cuida

As tarefas abaixo organizam o backlog funcional descrito na documentação do projeto. Sprint, estado e evidência devem ser atualizados conforme o histórico real.

## 1. Configurar aplicação e banco
- **Prioridade:** Alta
- **Descrição:** Configurar a aplicação Flask e a persistência relacional com SQLite.
- **Critérios de aceite:** aplicação inicia conforme o README; tabelas são criadas; registros persistem após reiniciar.
- **Sprint:** não confirmada.
- **Responsável informado:** Alysson.
- **Estado:** verificar no repositório e no Project.
- **Evidência:** inserir link real de commit ou execução.

## 2. Implementar contas e acesso
- **Prioridade:** Alta
- **Descrição:** Implementar cadastro, login, logout e perfis de usuário e gestor.
- **Critérios de aceite:** cadastro válido funciona; senhas são armazenadas com hash; páginas administrativas são restritas.
- **Sprint:** não confirmada.
- **Responsável informado:** Alysson.
- **Estado:** verificar.
- **Evidência:** inserir teste, commit ou captura real.

## 3. Registrar solicitações
- **Prioridade:** Alta
- **Descrição:** Permitir o registro de problemas com categoria, local, descrição e foto opcional.
- **Critérios de aceite:** usuário autenticado envia solicitação válida; dados aparecem nos detalhes e permanecem salvos; entradas inválidas são rejeitadas.
- **Sprint:** não confirmada.
- **Responsável informado:** Alysson.
- **Estado:** verificar.
- **Evidência:** inserir teste, commit ou captura real.

## 4. Acompanhar solicitações
- **Prioridade:** Alta
- **Descrição:** Disponibilizar listagem, detalhes, filtros e histórico das solicitações.
- **Critérios de aceite:** filtros funcionam e podem ser combinados; registros inexistentes retornam 404; mudanças ficam registradas.
- **Sprint:** não confirmada.
- **Responsável informado:** Alysson.
- **Estado:** verificar.
- **Evidência:** inserir teste, commit ou captura real.

## 5. Administrar categorias
- **Prioridade:** Média
- **Descrição:** Permitir que gestores cadastrem, editem e desativem categorias.
- **Critérios de aceite:** operações administrativas funcionam; usuários comuns não acessam essas funções; categorias inativas não podem ser usadas em novas solicitações.
- **Sprint:** não confirmada.
- **Responsável informado:** Alysson.
- **Estado:** verificar.
- **Evidência:** inserir teste, commit ou captura real.

## 6. Testar fluxos do sistema
- **Prioridade:** Alta
- **Descrição:** Implementar e executar testes de sistema dos principais fluxos.
- **Critérios de aceite:** pelo menos 16 testes de sistema executáveis; cobertura da interação até resposta/persistência; `pytest -q` executa sem falhas.
- **Sprint:** não confirmada.
- **Responsável informado:** Alysson.
- **Estado:** Concluído — 22 testes aprovados localmente e execução automática aprovada no GitHub Actions.
- **Evidência local:** captura da execução de `python -m pytest -q`: **22 passed, 7 warnings in 10.16s**. Os avisos são de depreciação do WTForms; não houve falhas.
- **Evidência CI:** [execução do GitHub Actions concluída com sucesso](https://github.com/A4726251/ppi-projeto/actions/runs/48454832031).

## 7. Preparar implantação
- **Prioridade:** Média
- **Descrição:** Preparar execução em produção e armazenamento persistente.
- **Critérios de aceite:** aplicação inicia com Gunicorn; banco e imagens usam armazenamento persistente; chave secreta vem de variável de ambiente.
- **Sprint:** não confirmada.
- **Responsável informado:** Alysson.
- **Estado:** configuração presente em `render.yaml`; publicação ainda não confirmada.
- **Evidência:** link público e logs sem segredos, se implantado.

## 8. Finalizar apresentação e registros
- **Prioridade:** Média
- **Descrição:** Finalizar documentação, quadro, evidências e registros individuais.
- **Critérios de aceite:** README permite configurar e testar; Project reflete o trabalho real; sprints e contribuições estão documentadas.
- **Sprint:** não confirmada.
- **Responsável informado:** Alysson.
- **Estado:** em preparação.
- **Evidência:** links reais para Project, documentação e commits.
