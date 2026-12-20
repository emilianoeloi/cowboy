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

## Instalar no Windows com WSL

O caminho recomendado para Windows é usar Ubuntu no WSL. O WSL pode ser
instalado no Windows 10 versão 2004 (build 19041) ou posterior e no Windows 11.
Consulte as [instruções oficiais da Microsoft](https://learn.microsoft.com/en-us/windows/wsl/install).

1. Abra o PowerShell como Administrador e execute:

   ```powershell
   wsl --install
   ```

2. Reinicie o computador quando solicitado. Na primeira abertura do Ubuntu,
   crie um usuário e uma senha Linux.
3. No terminal do Ubuntu, instale e verifique o compilador:

   ```bash
   sudo apt-get update
   sudo apt-get install gnucobol
   cobc --version
   ```

Execute `make`, `cobc` e o binário da calculadora no terminal do Ubuntu/WSL,
não no Git Bash. O WSL instala Ubuntu por padrão; se já houver uma distribuição
configurada, consulte a página da Microsoft para instalar ou selecionar Ubuntu.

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
