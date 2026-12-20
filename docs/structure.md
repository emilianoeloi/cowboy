---
type: architecture
area: project
verified: 2026-12-20
aliases: [repository map, where to put a file]
tags: [audience/agents]
---

# Estrutura do repositório

O repositório separa o programa COBOL, seus testes, a wiki e a configuração do
harness.

| Caminho | Responsabilidade |
|---|---|
| `src/CALCULADORA.cbl` | Programa executável e parágrafos de cálculo. |
| `tests/fitness/` | Regras estruturais para fontes COBOL. |
| `tests/unit/` | Cenários funcionais que executam o binário. |
| `docs/` | Vault Obsidian: schema, catálogo, histórico e páginas da wiki. |
| `Makefile` | Comandos de build, teste, validação e instalação do APM. |
| `apm.yml` | Dependências e metadados do pacote APM. |
| `apm.lock.yaml` | Resolução travada das dependências APM. |
| `.apm/skills/` | Skills locais instaláveis pelo pacote APM. |
| `.github/workflows/` | CI, validação de títulos de PR e automação de PRs de release. |
| `release-please-config.json` | Regras de versionamento e changelog do release-please. |
| `.release-please-manifest.json` | Versão base do release-please. |
| `tests/release/` | Guardrails da configuração de release. |
| `.github/ISSUE_TEMPLATE/` | Formulários de issue versionados. |
| `.github/PULL_REQUEST_TEMPLATE/` | Template de pull request versionado. |
| `.github/copilot-instructions.md` | Instruções do Copilot mantidas no repositório. |
| `CLAUDE.md` | Instruções específicas do Claude Code; importa `AGENTS.md`. |

## Arquivos gerados e locais

O `.gitignore` exclui `apm_modules/` e as saídas geradas pelo APM, como
`.claude/`, `.agents/`, `.github/agents/` e `.github/prompts/`. Eles são
regenerados a partir das dependências; não são a fonte versionada do harness.
As configurações pessoais do Obsidian em `.obsidian/` também ficam fora do Git.

## Onde colocar uma mudança

- Nova lógica COBOL: `src/CALCULADORA.cbl`.
- Teste estrutural ou funcional: `tests/fitness/` ou `tests/unit/`,
  respectivamente.
- Conhecimento durável do projeto: a página correspondente em `docs/`; novas
  páginas também entram em [[index]] e [[log]].
- Mudança de harness: a fonte do pacote APM ou `.apm/` local, não os artefatos
  instalados.
