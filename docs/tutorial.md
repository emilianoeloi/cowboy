---
type: process
area: learning
verified: 2026-12-02
aliases: [Agent Mode lesson, COBOL tutorial]
tags: [audience/learners, lang/cobol]
---

# Aprender Agent Mode com COBOL

Este roteiro usa uma calculadora COBOL existente para demonstrar como
instruções, ferramentas e testes ajudam um agente de programação. O código real
está em `src/CALCULADORA.cbl`; comece pela visão geral em [[overview]].

## Roteiro

1. Leia `AGENTS.md` e esta wiki para conhecer as regras e a estrutura.
2. Consulte [[calculadora]] e localize no fonte uma operação do menu.
3. Faça uma solicitação pequena no Copilot Agent Mode, como explicar um
   parágrafo ou propor um teste. Revise as alterações antes de aceitá-las.
4. Execute `make fitness` e `make test` conforme a tarefa; consulte [[setup]].
5. Se o código ou o comportamento documentado mudou, atualize as páginas
   afetadas e registre a ingestão em [[log]].

## Conceitos COBOL usados no exercício

O programa segue as quatro divisões convencionais: `IDENTIFICATION`,
`ENVIRONMENT`, `DATA` e `PROCEDURE`. A área `WORKING-STORAGE` declara dados
como `WS-NUMERO-1`; a lógica é organizada em parágrafos como
`CALCULAR-SOMA` e `CALCULAR-DIVISAO`.

No formato fixo adotado pelas regras do projeto, as colunas 1–6 são opcionais,
a coluna 7 indica comentários ou continuação, as colunas 8–11 são a Área A e
as colunas 12–72 são a Área B. As fitness functions conferem esses limites e
outras regras; veja [[architecture]].

## Formas de explorar

- **Chat:** peça explicações e investigue o comportamento antes de editar.
- **Prompts ou agentes instalados:** após instalar o harness com APM, explore
  os artefatos disponíveis para tarefas guiadas; veja [[apm]].
- **Leitura direta:** siga `INICIO` e os parágrafos `PERFORM` no fonte.

O tutorial antigo misturava estado de um projeto anterior com o atual. Esta
página descreve o código verificado em 2026-12-02 e evita estatísticas gerais
sem fonte indicada.
