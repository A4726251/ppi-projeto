# Documento final de entrega — IFCM Cuida

## 1. Identificação

- **Projeto:** IFCM Cuida
- **Responsável pelo desenvolvimento:** Alysson Daniel
- **Período de desenvolvimento:** outubro a dezembro de 2026
- **Modalidade:** desenvolvimento individual

## 2. Links obrigatórios para avaliação

- **Repositório de código-fonte (GitHub):** https://github.com/A4726251/ppi-projeto
- **Repositório de tarefas e planejamento (GitHub Projects):** https://github.com/users/A4726251/projects/1

Link adicional para demonstração, quando necessário:

- **Aplicação:** https://ifcmcuida.vercel.app

## 3. Objetivo do sistema

O IFCM Cuida é uma aplicação web destinada ao registro e acompanhamento de problemas de infraestrutura e manutenção escolar. O sistema centraliza as solicitações, permite que usuários informem detalhes do problema e oferece recursos administrativos para acompanhar e organizar os atendimentos.

## 4. Funcionalidades planejadas e situação de implementação

A tabela compara o escopo funcional documentado no backlog e no README com a implementação registrada no projeto.

| Funcionalidade planejada | Implementação no sistema | Situação |
|---|---|---|
| Cadastro de usuários | Formulário de cadastro com validação e armazenamento de senha com hash. | Implementada |
| Login e logout | Autenticação de usuários e encerramento de sessão. | Implementada |
| Perfis e controle de acesso | Separação entre usuário comum e administrador, com restrição das funções administrativas. | Implementada |
| Registro de problemas | Formulário com título/descrição, categoria, local e possibilidade de anexar fotografia. | Implementada |
| Consulta de solicitações | Listagem das ocorrências registradas. | Implementada |
| Filtros de consulta | Filtros por categoria, status e local. | Implementada |
| Detalhes e histórico | Página de detalhes e registro das atualizações da solicitação. | Implementada |
| Painel administrativo | Área restrita para acompanhamento e gerenciamento das solicitações. | Implementada |
| Atualização de status e prioridade | Administrador pode atualizar o andamento e a prioridade das solicitações. | Implementada |
| Gerenciamento de categorias | Recursos administrativos para criar e desativar categorias. | Implementada |
| Controle de solicitações arquivadas | Solicitações arquivadas ficam ocultas para usuários comuns e disponíveis para administradores. | Implementada |
| Persistência dos dados | SQLAlchemy com SQLite no ambiente local e PostgreSQL no ambiente configurado para nuvem. | Implementada |
| Armazenamento de fotografias | Upload de imagens no fluxo de solicitações; integração com Supabase Storage documentada para o ambiente publicado. | Implementada; conferir envio e visualização no ambiente publicado antes da demonstração |
| Testes de sistema | Suíte automatizada com 22 testes aprovados na execução registrada. | Implementada e testada |

## 5. Verificação e testes

O projeto contém testes automatizados em `tests/test_system.py`. A execução registrada em 12/12/2026 apresentou:

- **22 testes executados**
- **22 testes aprovados**
- **0 falhas**
- **0 testes ignorados**

Para executar os testes na raiz do repositório, após instalar as dependências, utilize:

```bash
python -m pytest -v
```

A execução também pode ser feita de forma resumida:

```bash
python -m pytest -q
```

A matriz de cobertura e o registro da execução estão em [docs/pds/execucao-testes.md](./pds/execucao-testes.md).

## 6. Planejamento e acompanhamento das tarefas

O planejamento e o acompanhamento das tarefas estão disponíveis no [GitHub Projects](https://github.com/users/A4726251/projects/1). O quadro foi organizado com as colunas:

1. A Fazer
2. Em Andamento
3. Em Teste
4. Concluído

As tarefas possuem descrição, critérios de aceite e indicação de responsável. O histórico de commits do GitHub registra atividade nos dias **30/10/2026, 10/12/2026, 12/12/2026 e 16/12/2026**. Essas datas são evidências dos dias em que houve commits no repositório. As atividades foram agrupadas em ciclos retrospectivos por tema, pois não foram recuperados registros suficientes para confirmar a quantidade, duração e datas de início e término das sprints originais. Portanto, os ciclos não devem ser interpretados como sprints oficiais.

**Histórico de commits:** [consultar todos os commits do repositório](https://github.com/A4726251/ppi-projeto/commits/main). As datas dos commits identificam os dias com registros versionados, mas não comprovam, sozinhas, todo o período de trabalho realizado.

Documentos complementares:
- [Backlog priorizado](./pds/backlog.md)
- [Registro retrospectivo do desenvolvimento](./pds/registro-retrospectivo-desenvolvimento.md)
- [Contribuições individuais](./pds/contribuicoes.md)
- [Evidências dos testes](./pds/execucao-testes.md)

## 7. Responsabilidade pelo desenvolvimento

O projeto foi desenvolvido individualmente por Alysson Daniel. O planejamento, a implementação, a configuração da persistência, a interface, as funcionalidades administrativas, os testes e a documentação ficaram sob sua responsabilidade.

## 8. Documentação e execução

As instruções de instalação, configuração e execução local, as dependências, as informações sobre banco de dados e as contas de demonstração estão no [README principal](../README.md).

## 9. Considerações finais

O IFCM Cuida reúne as funcionalidades planejadas para registrar, consultar e acompanhar problemas de infraestrutura escolar, além de oferecer ferramentas administrativas e controle de acesso. A implementação está documentada no repositório de código, enquanto o planejamento e o acompanhamento das tarefas estão registrados no GitHub Projects.

Este documento consolida os links obrigatórios e a relação entre as funcionalidades planejadas e as implementadas para apoiar a avaliação final do projeto.
