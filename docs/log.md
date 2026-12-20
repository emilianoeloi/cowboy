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

## [2026-12-20] project | Atualização da origem das skills APM

- As skills `llm-wiki` e `wiki-sync` agora usam `allanscofield/llm-wiki#main`,
  onde o PR #1 de correção do frontmatter foi incorporado.
- Removido o alvo `vscode`, alias depreciado de `copilot`.

## [2026-12-20] project | Automação de PRs de release

- Adicionado o skill `ci-automerge` como dependência do APM e aplicadas suas
  orientações de Conventional Commits e release-please.
- O skill usa um snapshot local do APM `v2.6.0` para evitar colisão entre uma
  dependência raiz e uma subpasta do mesmo repositório.
- O workflow abre e atualiza PRs de release; o merge e a publicação continuam
  dependendo de aprovação humana.

## [2026-12-20] project | Instalação do GnuCOBOL no Windows

- Documentado o WSL com Ubuntu como caminho recomendado para instalar o
  GnuCOBOL no Windows, incluindo os comandos de instalação e verificação.
- Sincronizadas as instruções dos READMEs em português, inglês e chinês,
  `docs/setup.md` e as mensagens de ajuda do `Makefile`, em resposta à issue #11.
