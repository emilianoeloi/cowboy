---
type: meta
area: wiki
verified: 2026-12-02
aliases: [wiki schema, wiki conventions, canonical memory]
tags: [kind/schema, audience/agents]
---

# AGENTS — Schema da wiki

Leia esta página antes de criar ou alterar páginas em `docs/`. Esta pasta é o
vault Obsidian e a memória canônica do projeto.

## Fonte da verdade

O código e as configurações do repositório são a fonte da verdade. A wiki
explica e conecta essas fontes, mas nunca as substitui. Se houver divergência,
corrija a wiki e registre a correção em [[log]].

Esta wiki é a memória canônica do projeto: fatos duráveis e convenções de
colaboração devem ser integrados aqui, sem manter uma cópia paralela. Não
registre credenciais, dados pessoais ou informações sensíveis.

## Contrato das páginas

Toda página Markdown precisa deste frontmatter:

```yaml
---
type: architecture
area: project
verified: 2026-12-02
aliases: [optional, unique, up to eight]
tags: [tool/make]
---
```

- `type`: `core`, `ui`, `hub`, `architecture`, `pattern`, `process` ou `meta`.
- `area`: um único slug kebab-case; use o mesmo domínio em páginas relacionadas.
- `verified`: data ISO da última checagem contra o código ou configuração.
- `aliases`: até oito, únicos em toda a wiki; use termos de produto e símbolos.
- `tags`: somente facetas `gate/`, `kind/`, `tool/`, `lang/`, `audience/` ou
  `status/`; não duplique propriedades como `type/` ou `area/`.

Use um H1 por página, nomes curtos em kebab-case e uma página por assunto.
Considere dividir páginas que ultrapassem aproximadamente 150 linhas.

## Links e organização

A wiki permanece plana. Use wikilinks apenas entre páginas do vault, como
`[[calculadora]]` ou `[[architecture#Fluxo]]`. Para código e arquivos externos
ao vault, use caminhos em código inline relativos à raiz do repositório, como
`src/CALCULADORA.cbl`.

Toda página nova precisa de uma entrada em [[index]] e de ao menos um link
entrante. Não use links Markdown entre páginas do vault.

## Operações

### Ingestão

1. Verifique os fatos no código, nos testes e nas configurações.
2. Atualize as páginas existentes antes de criar páginas duplicadas.
3. Atualize `verified`, aliases e tags das páginas revisadas.
4. Atualize [[index]] para qualquer página criada ou renomeada.
5. Acrescente uma entrada ao final de [[log]].

### Consulta

Use [[index]] para localizar o domínio e confirme no código qualquer detalhe
necessário para responder. Uma análise útil e durável deve ser integrada à
página apropriada.

### Auditoria

Verifique frontmatter, links, órfãos, cobertura do índice, aliases, tags,
contradições e afirmações desatualizadas. Registre o resultado em [[log]], mesmo
quando não houver correções.

## Log e manutenção

> [!warning] O log é append-only
> Nunca edite entradas antigas. Corrija fatos antigos com uma nova entrada e a
> página atualizada correspondente.

Cabeçalhos do log usam `## [YYYY-MM-DD] tipo | título curto`; tipos permitidos:
`bootstrap`, `ingest`, `query`, `lint` e `project`.

`wiki.base` gera as visualizações do Obsidian a partir do frontmatter. Não altere
seu YAML sem validar o arquivo em uma visualização do Obsidian.
