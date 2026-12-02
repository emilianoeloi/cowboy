# AGENTS.md - Instruções Globais para Agentes

## Sobre Este Projeto

Este é o projeto Calculadora COBOL, com soma, subtração, multiplicação,
divisão, logaritmo base 10 e juros simples.
O projeto usa COBOL para ensinar Agent Mode.

## Antes de escrever código — leitura obrigatória da wiki

A wiki do projeto fica em `docs/` e seu catálogo está em `docs/index.md`.
Antes de criar ou editar código em `src/`:

1. Leia `docs/AGENTS.md` e `docs/index.md`.
2. Leia as páginas relacionadas à tarefa:
   - Calculadora: `docs/calculadora.md` e `docs/architecture.md`.
   - Estrutura do repositório: `docs/structure.md`.
   - Build, testes ou dependências: `docs/setup.md` e `docs/apm.md`.
3. Na primeira resposta substantiva, comece com `Wiki: <páginas lidas>`.
   Se nenhuma página for aplicável, escreva `Wiki: none` e explique o motivo.
4. Se a mudança alterar algo documentado, atualize as páginas afetadas e
   acrescente uma entrada ao `docs/log.md` na mesma tarefa.

---

## Sobre COBOL

COBOL significa Common Business-Oriented Language.
Foi criada em 1959.
É uma das linguagens mais antigas ainda em uso.
Roda sistemas bancários no mundo todo.

### Características do COBOL
- Linguagem verbosa e legível
- Estrutura em divisões (DIVISIONS)
- Colunas fixas (área A e área B)
- Nomes descritivos em inglês

---

## Estrutura de um Programa COBOL

Todo programa COBOL tem 4 divisões:

```cobol
IDENTIFICATION DIVISION.
    (identifica o programa)

ENVIRONMENT DIVISION.
    (configurações de ambiente)

DATA DIVISION.
    (declaração de variáveis)

PROCEDURE DIVISION.
    (lógica do programa)
```

---

## Convenções de Código

### Formatação
- Colunas 1-6: números de linha (opcional)
- Coluna 7: indicador (* para comentário)
- Colunas 8-11: Área A (divisões, seções, parágrafos)
- Colunas 12-72: Área B (código)
- Colunas 73-80: ignoradas

### Estilo
- Use MAIÚSCULAS para palavras reservadas
- Nomes descritivos com hífens (WS-NUMERO-1)
- Comentários em português
- Um ponto final em cada sentença

### Nomenclatura de Variáveis
- Prefixo WS- para Working Storage
- Nomes descritivos
- Máximo 30 caracteres
- Exemplo: WS-NUMERO-PRIMEIRO

---

## Estrutura de Pastas

```
cowboy/
├── AGENTS.md
├── CLAUDE.md
├── Makefile
├── apm.yml / apm.lock.yaml
├── src/CALCULADORA.cbl
├── tests/
│   ├── fitness/
│   └── unit/
├── docs/                         ← Wiki Obsidian do projeto
│   ├── AGENTS.md                 ← Schema e operações da wiki
│   ├── index.md                  ← Catálogo de páginas
│   └── *.md                      ← Páginas de domínio
└── .github/
    ├── copilot-instructions.md
    ├── ISSUE_TEMPLATE/
    ├── PULL_REQUEST_TEMPLATE/
    ├── skills/conversa-release/
    └── workflows/
```

Agentes e prompts instalados pelo APM são artefatos ignorados pelo Git. Consulte
`docs/apm.md` para a origem e o fluxo de instalação.

---

## Regras para Agentes

### Sempre Faça
- Use a estrutura padrão de 4 divisões
- Declare todas as variáveis na DATA DIVISION
- Comente o código em português
- Termine sentenças com ponto final
- Use STOP RUN para encerrar

### Nunca Faça
- Não use colunas além da 72
- Não esqueça os pontos finais
- Não misture áreas A e B
- Não use caracteres especiais em nomes

---

## Comandos Disponíveis

```bash
# Instalar o harness (hooks, skills, gate de fase) via APM
make apm-install

# Executar fitness functions de arquitetura (sensores estruturais)
make fitness
# ou: python3 -m unittest discover -s tests/fitness

# Executar testes unitários funcionais da calculadora
make test-unit
# ou: python3 -m unittest discover -s tests/unit

# Executar bateria completa de testes (fitness e unitários)
make test

# Compilar o programa
make build
# ou: cobc -x -o calculadora src/CALCULADORA.cbl

# Executar o programa
make run
# ou: ./calculadora

# Executar teste automatizado (smoke test)
make smoke-test

# Compilar com debug
cobc -x -debug -o calculadora src/CALCULADORA.cbl

# Verificar sintaxe sem compilar
make syntax
# ou: cobc -fsyntax-only src/CALCULADORA.cbl
```

---

## Harness e fase da change

Hooks, gate de fase (proposal/apply) e skills de SDLC vêm do pacote APM
`emilianoeloi/apm` (ver `apm.yml`). Rode `make apm-install` após clonar.
---

## Tipos de Dados Comuns

```cobol
* Número inteiro de 5 dígitos
01 WS-NUMERO        PIC 9(5).

* Número com sinal
01 WS-VALOR         PIC S9(5).

* Número decimal (2 casas)
01 WS-PRECO         PIC 9(5)V99.

* Texto de 20 caracteres
01 WS-NOME          PIC X(20).

* Número editado para display
01 WS-DISPLAY       PIC Z(4)9.
```

---

## Metodologia SDLC (OpenSpec + OpenSPDD)

O ciclo de vida de desenvolvimento (SDLC) segue estritamente o pipeline de 5 fases:

```
[0] explorar ──> [1] propose ──> [1] analysis ──> [1] reasons-canvas ──> [2] generate
(cobol-vibecoder) (cobol-planner) (cobol-planner)   (cobol-planner)      (cobol-coder)
```

1. **[0] Explorar (`cobol-vibecoder`)**: Exploração de contexto, definição da change em kebab-case e ativação da fase `proposal`.
2. **[1] Propose (`cobol-planner` / `opsx-propose`)**: Criação da proposta formal em `openspec/changes/<change>/` e validação com `openspec validate <change> --strict`.
3. **[1] Analysis (`cobol-planner` / `spdd-analysis`)**: Análise técnica e de risco das 4 divisões COBOL em `spdd/analysis/`.
4. **[1] Reasons-Canvas (`cobol-planner` / `spdd-reasons-canvas`)**: Estruturação do contrato executável de 7 dimensões em `spdd/prompt/`.
5. **[2] Generate (`cobol-coder` / `spdd-generate`)**: Promoção da fase para `apply`, implementação estrita em `src/CALCULADORA.cbl`, compilação, teste funcional e validação dos 13 testes de arquitetura (`make fitness`).

---

## Agentes Disponíveis

| Agente | Arquivo | Uso |
|--------|---------|-----|
| COBOL Vibecoder | `.github/agents/cobol-vibecoder.agent.md` | Orquestrador: [0] Explorar & Conectar Planner → Coder → Reviewer → README |
| COBOL Planner | `.github/agents/cobol-planner.agent.md` | Planejador SDLC: [1] Propose (opsx), Analysis (spdd) e REASONS Canvas (spdd) |
| COBOL Coder | `.github/agents/cobol-coder.agent.md` | Implementador: [2] Generate (spdd-generate), compilação e fitness gates |
| COBOL Reviewer | `.github/agents/cobol-reviewer.agent.md` | Revisor: [3] Revisar qualidade do código COBOL e conformidade do SDLC |
| README Writer | `.github/agents/readme-writer.agent.md` | Documentador: [4] Sincronizar READMEs em PT-BR, EN e ZH |

---

## Skills Disponíveis

| Skill | Arquivo | Uso |
|-------|---------|-----|
| cobol-calculadora | `.github/skills/cobol-calculadora/SKILL.md` | Criar calculadoras e operações em COBOL |
| readme-manutencao | `.github/skills/readme-manutencao/SKILL.md` | Manter READMEs sincronizados em 3 idiomas |

---

## Prompts Disponíveis

| Prompt | Arquivo | Uso |
|--------|---------|-----|
| Criar Programa | `.github/prompts/criar-programa.prompt.md` | Criar o programa COBOL do zero |
| Implementar Soma | `.github/prompts/implementar-soma.prompt.md` | Adicionar operação de soma |
| Implementar Subtração | `.github/prompts/implementar-subtracao.prompt.md` | Adicionar operação de subtração |
| Testar Programa | `.github/prompts/testar-programa.prompt.md` | Compilar e testar o programa |
| Atualizar README | `.github/prompts/atualizar-readme.prompt.md` | Sincronizar os 3 READMEs |
| Implementar Logaritmo | `.github/prompts/implementar-log.prompt.md` | Adicionar operação de logaritmo (base 10) |
| Manutenção do Repositório | `.github/prompts/manutencao-repositorio.prompt.md` | Manutenção geral do projeto |

---

## Contexto para o Agente

Este projeto é didático.
O objetivo é aprender Agent Mode.
Usando COBOL como exemplo.

Mantenha o código simples.
Explique cada parte.
O aprendizado é mais importante que a eficiência.
