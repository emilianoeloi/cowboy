---
type: process
area: development
verified: 2026-12-02
aliases: [development setup, install GnuCOBOL]
tags: [tool/gnu-cobol, tool/make]
---

# Ambiente, build e testes

O projeto usa GnuCOBOL para compilar `src/CALCULADORA.cbl`, Python `unittest`
para os testes e Make para oferecer os comandos usuais. Os alvos e suas
implementações estão no `Makefile`.

## Pré-requisitos

- GnuCOBOL (`cobc`) para compilação, checagem de sintaxe e testes funcionais.
- Python 3 para as suítes `unittest`.
- GNU Make para os comandos abaixo.
- Opcional: CLI do APM para instalar o harness declarado em `apm.yml`.

## Comandos

| Comando | Resultado |
|---|---|
| `make fitness` | Executa as fitness functions em `tests/fitness/`. |
| `make build` | Compila o programa para `./calculadora`. |
| `make test-unit` | Compila e executa os testes funcionais em `tests/unit/`. |
| `make test` | Executa fitness functions e testes funcionais. |
| `make syntax` | Confere a sintaxe do fonte com `cobc`. |
| `make smoke-test` | Compila e executa um cenário de soma. |
| `make run` | Executa o binário já compilado. |
| `make check` | Executa fitness e, se `cobc` estiver instalado, a checagem de sintaxe. |
| `make apm-install` | Instala o harness APM; consulte [[apm]]. |
| `make apm-frozen` | Instala usando o lockfile, via `apm install --frozen`. |

Para executar diretamente, use `cobc -x -o calculadora src/CALCULADORA.cbl`
e depois `./calculadora`. Para remover binários e caches locais, use
`make clean`.
