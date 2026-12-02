---
type: meta
area: wiki
verified: 2026-12-02
aliases: [wiki history, change timeline]
tags: [kind/append-only-log]
---

# Log da wiki

> [!warning] Append-only
> Acrescente novas entradas ao final; não reescreva o histórico.

Formato: `## [YYYY-MM-DD] tipo | título` (tipos: `bootstrap`, `ingest`,
`query`, `lint`, `project`).

## [2026-12-02] bootstrap | Criação da wiki

- Criada a wiki Obsidian em `docs/`, em português do Brasil, como memória
  canônica do projeto, por decisão do usuário.
- Criados o schema [[AGENTS]], o catálogo [[index]], as visualizações
  `wiki.base` e as páginas iniciais do projeto.

## [2026-12-02] ingest | Migração da documentação existente

- Conteúdo útil de `docs/TUTORIAL.md` e `docs/LEITURA_VOZ_ALTA.md` foi
  consolidado e atualizado em [[tutorial]], [[overview]] e [[calculadora]].
- A documentação APM anterior foi consolidada em [[apm]], conferida contra
  `apm.yml`, `Makefile`, `.gitignore` e as instruções do projeto.
- Relatórios antigos de APM foram substituídos por apontadores para [[apm]].
  Alegações genéricas, dados pessoais e estados de credenciais ou tarefas que
  não representam o estado atual não foram migrados.
