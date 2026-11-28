# Prompt Optimization & Evaluation Lab

Este projeto é um módulo do **CTeCL (Computational Linguistics & AI Research Lab)** focado em benchmarking sistemático de estratégias de prompt engineering.

## 🎯 Objetivo
Comparar a eficácia de três estratégias fundamentais (Zero-Shot, Few-Shot e Chain-of-Thought) na tarefa de [inserir tarefa, ex: Extração de Entidades / Q&A], utilizando métricas objetivas de acurácia.

## 🏗️ Arquitetura
O projeto segue o padrão de design **Strategy Pattern**, permitindo a troca de prompts sem alterar a lógica de execução do cliente LLM.

```text
src/
├── client.py       # Wrapper singleton para a API (OpenAI/Anthropic)
├── strategies.py   # Definição declarativa dos templates de prompt
└── evaluator.py    # Pipeline de execução e cálculo de métricas
```
