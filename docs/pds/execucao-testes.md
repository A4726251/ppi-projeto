# Evidências de execução dos testes — IFCM Cuida

## Como executar

No terminal, dentro da pasta do projeto, instale as dependências:

```bash
pip install -r requirements.txt
```

Execute os testes:

```bash
python -m pytest -q
```

O comando acima corresponde ao utilizado na execução registrada na captura de tela.

## Registro da execução real

- **Data:** 12/12/2026 (data identificada pelo arquivo da captura enviada).
- **Executado por:** Alysson Daniel.
- **Commit testado:** não aparece na captura de tela; não foi possível identificá-lo.
- **Comando executado:** `python -m pytest -q`.
- **Testes aprovados:** 22.
- **Testes com falha:** 0.
- **Testes ignorados:** 0.
- **Avisos (warnings):** 7.
- **Tempo de execução:** 10,16 segundos.
- **Resultado:** execução concluída com sucesso — **22 passed, 7 warnings in 10.16s**.
- **Evidência:** captura de tela da execução no terminal do Windows, apresentada durante a atualização desta documentação.

### Observação sobre os avisos

A captura registra avisos de depreciação do WTForms relacionados ao uso de tuplas nas opções de campos SelectField. Esses avisos não impediram a execução: os 22 testes foram aprovados. A mensagem informa que esse uso deverá ser substituído por `SelectChoice` em uma versão futura do WTForms.

## Matriz de cobertura

A captura mostra o resumo final da execução e alguns nomes associados aos avisos, mas não apresenta a lista completa dos testes coletados. Por isso, não é possível confirmar somente por essa imagem quais testes cobrem cada fluxo abaixo.

| Fluxo | Nome do teste existente | Resultado real | Evidência |
|---|---|---|---|
| Cadastro | `test_registration_creates_user_with_password_hash` | O nome aparece no resumo de avisos; o resultado geral da suíte foi aprovado. | Captura da execução |
| Login e logout | Não identificável na captura | Não é possível separar o resultado por fluxo apenas pelo resumo. | Consultar arquivo de testes |
| Permissões | Não identificável na captura | Não é possível separar o resultado por fluxo apenas pelo resumo. | Consultar arquivo de testes |
| Registro de solicitação | Não identificável na captura | Não é possível separar o resultado por fluxo apenas pelo resumo. | Consultar arquivo de testes |
| Validação de campos | `test_registration_rejects_mismatched_passwords`; `test_registration_rejects_duplicate_email` | Os nomes aparecem no resumo de avisos; o resultado geral da suíte foi aprovado. | Captura da execução |
| Filtros e listagem | Não identificável na captura | Não é possível separar o resultado por fluxo apenas pelo resumo. | Consultar arquivo de testes |
| Detalhes e histórico | `test_admin_can_update_report_and_create_history` | O nome aparece no resumo de avisos; o resultado geral da suíte foi aprovado. | Captura da execução |
| Categorias | Não identificável na captura | Não é possível separar o resultado por fluxo apenas pelo resumo. | Consultar arquivo de testes |
| Upload de imagem | Não identificável na captura | Não é possível separar o resultado por fluxo apenas pelo resumo. | Consultar arquivo de testes |
| Persistência | Não identificável na captura | Não é possível separar o resultado por fluxo apenas pelo resumo. | Consultar arquivo de testes |

**Importante:** os nomes listados na matriz são os que aparecem na seção de avisos da captura, e não representam necessariamente todos os testes executados. Para preencher os demais fluxos com precisão, é necessário conferir o conteúdo de `tests/test_system.py` e, se necessário, executar os testes com saída detalhada.

A execução registrada comprova que 22 testes passaram nessa ocasião. A identificação do commit testado e a associação individual de cada teste aos fluxos da matriz dependem de evidências adicionais.
