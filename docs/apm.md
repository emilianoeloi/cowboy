---
type: process
area: tooling
verified: 2026-12-20
aliases: [Agent Package Manager, harness distribution]
tags: [tool/apm, audience/agents]
---

# Harness de desenvolvimento via APM

O repositório declara suas dependências de harness em `apm.yml` e fornece
alvos Make para instalá-las. A configuração atualmente lista o pacote
`emilianoeloi/apm` na versão `v0.1.0`, além das skills `llm-wiki` e `wiki-sync`
do repositório `allanscofield/llm-wiki`, referenciadas pela branch `main`.
A correção de frontmatter do PR #1 foi incorporada a essa branch.
O skill `ci-automerge` foi adicionado como pacote local em
`.apm/skills/ci-automerge`, usando um snapshot do
[`emilianoeloi/apm` em `v2.6.0`](https://github.com/emilianoeloi/apm/tree/v2.6.0/.apm/skills/ci-automerge).
Essa cópia local evita declarar ao mesmo tempo o pacote raiz e uma subpasta do
mesmo repositório, combinação que o APM rejeita.

O skill fornece orientações de release com Conventional Commits e
`release-please`. Neste repositório, o bot abre e atualiza o PR de release,
mas não o mescla; o merge continua sendo uma aprovação humana. O `version` de
`apm.yml` descreve o pacote APM e não é sincronizado com a versão de release
do aplicativo.

O `apm.lock.yaml` registra a resolução das dependências. O conteúdo efetivo
instalado pode ser encontrado localmente em `apm_modules/`, que é ignorado pelo
Git.

## Instalação e reprodução

| Comando | Comportamento |
|---|---|
| `make apm-install` | Executa `apm install` usando o manifesto. |
| `make apm-frozen` | Executa `apm install --frozen` usando o lockfile. |

Os comandos são definidos no `Makefile`. O harness instalado gera arquivos de
agentes e prompts para os hosts configurados; as saídas `.claude/`, `.agents/`,
`.github/agents/`, `.github/prompts/` e arquivos APM em `.github/hooks/` são
ignoradas pelo Git conforme `.gitignore`.

> [!important]
> Edite a fonte do pacote APM para alterar o harness. Não edite cópias
> instaladas nem trate `apm_modules/` como fonte versionada do projeto.

## Responsabilidades

- `apm.yml` declara metadados, alvos e dependências.
- `apm.lock.yaml` fixa a resolução usada pelo modo `--frozen`.
- `Makefile` expõe os comandos de instalação.
- `CLAUDE.md` documenta o uso do harness e restringe edição das saídas geradas.
- `AGENTS.md` aponta a instalação do harness como etapa após clonar o projeto.

Os quality gates do programa não exigem a instalação do APM: testes, build e
checagem COBOL são documentados em [[setup]].

## Histórico da migração

Os relatórios anteriores em `HARNESS_CLAUDE_CODE.md` e `VALIDACAO_APM.md` foram
reduzidos a apontadores para esta página. Suas observações sobre branches,
credenciais, tarefas pendentes e estados específicos de commits eram
temporárias ou não descreviam a configuração atual. As comparações genéricas
com ferramentas externas também não foram mantidas, pois não eram necessárias
para operar o harness deste repositório.
