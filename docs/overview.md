---
type: hub
area: project
verified: 2026-12-02
aliases: [cowboy project, COBOL Agent Mode]
tags: [audience/learners, lang/cobol]
---

# Visão geral do Cowboy

O Cowboy é um projeto didático que explora o GitHub Copilot Agent Mode por meio
de uma calculadora escrita em COBOL. O programa atual oferece soma, subtração,
multiplicação, divisão, logaritmo base 10 e juros simples em uma execução
interativa por vez.

O código executável está em `src/CALCULADORA.cbl`. As regras arquiteturais e os
testes funcionais ficam em `tests/fitness/` e `tests/unit/`. O uso e as
ferramentas de desenvolvimento estão em [[setup]]; a organização do código está
em [[architecture]] e as operações em [[calculadora]].

## Mapa de leitura

- Para entender as decisões do código: [[architecture]].
- Para compilar, executar e testar: [[setup]].
- Para aprender usando o projeto: [[tutorial]].
- Para localizar arquivos: [[structure]].
- Para entender o harness: [[apm]].
