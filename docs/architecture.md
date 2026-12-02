---
type: architecture
area: calculator
verified: 2026-12-02
aliases: [COBOL architecture, program structure]
tags: [lang/cobol]
---

# Arquitetura da calculadora

O projeto tem um único programa COBOL em `src/CALCULADORA.cbl`. A divisão
`PROCEDURE DIVISION` organiza a execução em parágrafos chamados por `PERFORM`;
as variáveis da execução ficam em `WORKING-STORAGE SECTION`.

## Fluxo

```mermaid
flowchart TD
    A[INICIO] --> B[Exibir cabeçalho e menu]
    B --> C{Opção}
    C -->|1 a 4| D[Ler dois números]
    C -->|5| E[Ler número para logaritmo]
    C -->|6| F[Ler dados de juros]
    C -->|inválida| G[Exibir erro e encerrar]
    D --> H[Calcular operação]
    E --> H
    F --> H
    H --> I[Exibir resultado]
    I --> J[STOP RUN]
```

O programa termina depois de uma operação. A opção selecionada determina qual
parágrafo de leitura e cálculo é executado; [[calculadora]] detalha as regras de
cada operação.

## Verificações

`tests/fitness/test_cobol_architecture.py` verifica limites de colunas,
presença e ordem das quatro divisões, localização de cabeçalhos, prefixo `WS-`,
encerramento com `STOP RUN` e indicador de comentário na coluna 7. A suíte
também contém fixtures negativas para confirmar que os detectores encontram
violações.

`tests/unit/test_calculadora.py` executa o binário com entradas simuladas e
verifica as operações, as mensagens de erro e a opção inválida. [[setup]]
descreve os comandos para rodar essas suítes.
