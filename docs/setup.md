---
type: process
area: development
verified: 2026-12-20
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
| `make test-release-config` | Valida a configuração de Conventional Commits e release-please. |
| `make apm-install` | Instala o harness APM; consulte [[apm]]. |
| `make apm-frozen` | Instala usando o lockfile, via `apm install --frozen`. |

## Releases

O workflow de títulos valida Conventional Commits. Após cada push em `main`,
release-please abre ou atualiza um PR com a versão e o `CHANGELOG.md`. O bot
não mescla esse PR nem publica a release antes do merge humano. A primeira
versão gerenciada parte da release existente `v1.2.0`.
Para criar o PR, o repositório precisa permitir que GitHub Actions criem e
aprovem PRs; esse recurso não habilita auto-merge no workflow.

Para executar diretamente, use `cobc -x -o calculadora src/CALCULADORA.cbl`
e depois `./calculadora`. Para remover binários e caches locais, use
`make clean`.
