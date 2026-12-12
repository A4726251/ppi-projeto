# Evidências de execução dos testes — IFCM Cuida

## Como executar

No terminal, dentro da pasta do projeto, instale as dependências:

```bash
pip install -r requirements.txt
```

Para exibir o nome e o resultado de cada teste, execute:

```bash
python -m pytest -v
```

Para uma saída resumida, também é possível utilizar `python -m pytest -q`.

## Registro da execução real

- **Data:** 12/12/2026.
- **Executado por:** Alysson Daniel.
- **Commit testado:** não identificado nas evidências enviadas.
- **Comando detalhado:** `python -m pytest -v`.
- **Arquivo de testes:** `tests/test_system.py`.
- **Testes executados:** 22.
- **Testes aprovados:** 22.
- **Testes com falha:** 0.
- **Testes ignorados:** 0.
- **Resultado:** todos os 22 testes listados foram exibidos com o status `PASSED`.
- **Tempo e avisos:** na execução resumida apresentada anteriormente, o Pytest informou 10,16 segundos e 7 avisos (warnings).

### Observação sobre os avisos

Os 7 avisos registrados na execução resumida são avisos de depreciação do WTForms relacionados ao uso de tuplas nas opções de campos SelectField. Eles não impediram a execução dos testes. A mensagem recomenda utilizar `SelectChoice` em uma versão futura do WTForms.

## Matriz de cobertura

A lista detalhada abaixo foi transcrita da saída do comando `python -m pytest -v` enviada para a documentação. Todos os testes apresentados terminaram com `PASSED`.

| Fluxo | Nome do teste existente | Resultado real | Evidência |
|---|---|---|---|
| Página inicial e acesso | `test_home_redirects_anonymous_user_to_login`; `test_login_page_is_available` | 2 aprovados | Saída detalhada do Pytest registrada por Alysson Daniel |
| Cadastro | `test_registration_creates_user_with_password_hash` | 1 aprovado | Saída detalhada do Pytest registrada por Alysson Daniel |
| Validação do cadastro | `test_registration_rejects_mismatched_passwords`; `test_registration_rejects_duplicate_email` | 2 aprovados | Saída detalhada do Pytest registrada por Alysson Daniel |
| Login e logout | `test_login_accepts_valid_credentials`; `test_login_rejects_invalid_password`; `test_logout_ends_session` | 3 aprovados | Saída detalhada do Pytest registrada por Alysson Daniel |
| Permissões e autenticação | `test_report_list_requires_authentication`; `test_new_report_page_requires_authentication`; `test_regular_user_cannot_access_admin_dashboard`; `test_regular_user_cannot_create_category` | 4 aprovados | Saída detalhada do Pytest registrada por Alysson Daniel |
| Registro de solicitação | `test_authenticated_user_can_open_report_form`; `test_report_creation_persists_report_and_initial_history` | 2 aprovados | Saída detalhada do Pytest registrada por Alysson Daniel |
| Validação de solicitação | `test_report_form_rejects_invalid_fields`; `test_new_report_rejects_inactive_category` | 2 aprovados | Saída detalhada do Pytest registrada por Alysson Daniel |
| Upload de imagem | `test_report_creation_accepts_photo` | 1 aprovado | Saída detalhada do Pytest registrada por Alysson Daniel |
| Filtros e listagem | `test_report_filters_by_category_status_and_location` | 1 aprovado | Saída detalhada do Pytest registrada por Alysson Daniel |
| Detalhes da solicitação | `test_report_detail_returns_not_found_for_missing_report` | 1 aprovado | Saída detalhada do Pytest registrada por Alysson Daniel |
| Histórico e atualização | `test_admin_can_update_report_and_create_history` | 1 aprovado | Saída detalhada do Pytest registrada por Alysson Daniel |
| Categorias | `test_admin_can_create_category`; `test_admin_can_deactivate_category` | 2 aprovados | Saída detalhada do Pytest registrada por Alysson Daniel |

**Total: 22 testes aprovados.**

## Conclusão

A execução detalhada demonstra que os 22 testes listados em `tests/test_system.py` foram aprovados. A suíte verifica páginas e autenticação, cadastro, permissões, registro e consulta de solicitações, filtros, histórico, categorias e envio de fotografia.

O hash do commit correspondente a essa execução não consta na saída de execução disponível e, portanto, permanece não identificado.
