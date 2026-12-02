---
type: core
area: calculator
verified: 2026-12-02
aliases: [calculadora, CALCULAR-SOMA]
tags: [lang/cobol]
---

# Calculadora COBOL

O programa `src/CALCULADORA.cbl` apresenta um menu, lê os dados da operação
selecionada, calcula e exibe o resultado. O fluxo principal é o parágrafo
`INICIO`; o desenho geral está em [[architecture]].

## Operações e entradas

| Opção | Parágrafo | Regra observada no código |
|---|---|---|
| 1 — Soma | `CALCULAR-SOMA` | Soma `WS-NUMERO-1` e `WS-NUMERO-2`. |
| 2 — Subtração | `CALCULAR-SUBTRACAO` | Subtrai o segundo número do primeiro; o resultado aceita sinal. |
| 3 — Multiplicação | `CALCULAR-MULTIPLICACAO` | Multiplica os dois números inteiros de entrada. |
| 4 — Divisão | `CALCULAR-DIVISAO` | Divide o primeiro número pelo segundo e mostra duas casas decimais. |
| 5 — Logaritmo | `CALCULAR-LOG` | Calcula `FUNCTION LOG10` para entrada maior que zero. |
| 6 — Juros simples | `CALCULAR-JUROS` | Calcula `capital × taxa × tempo / 100` e soma os juros ao capital. |

As opções de 1 a 4 leem dois valores em `WS-NUMERO-1` e `WS-NUMERO-2`. O
logaritmo lê somente o primeiro número. Juros simples leem `WS-CAPITAL`,
`WS-TAXA-JUROS` e `WS-TEMPO-JUROS`.

## Validações e resultados

- A divisão encerra com mensagem de erro quando o divisor é zero.
- O logaritmo encerra com mensagem de erro quando o argumento não é positivo.
- Juros simples rejeitam capital, taxa ou tempo negativos.
- Uma opção fora de 1 a 6 é informada como inválida e encerra o programa.
- Juros e montante são exibidos com duas casas decimais; divisão também exibe
  duas casas e logaritmo exibe seis.

Cada execução processa uma operação e termina. O comportamento é coberto por
`tests/unit/test_calculadora.py`; para compilar e executar, consulte [[setup]].
