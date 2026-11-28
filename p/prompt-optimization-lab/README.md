# Prompt Optimization & Evaluation Lab

This project is a module on **CTeCL (Computational Linguistics & AI Research Lab)** focused on systematic benchmarking of prompt engineering strategies.

## 🎯 Goal
Compare the **effectiveness** of 3 fundamental strategies (Zero-Shot, Few-Shot, and Chain-of-Thought) in [e.g., Named Entity Recognition / Q&A], using objective accuracy metrics.

## 🏗️ Architecture
The project follows the **Strategy** design pattern, allowing prompts to be swapped without altering the LLM client's execution logic.

```text
src/
├── client.py       # Singleton wrapper for the API (OpenAI/Anthropic)
├── strategies.py   # Declarative definition of prompt templates
└── evaluator.py    # Execution pipeline and metrics calculation
```
