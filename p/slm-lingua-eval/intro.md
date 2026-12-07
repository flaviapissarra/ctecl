# slm-lingua-eval

**Asynchronous SLM-as-a-Judge Linguistic Benchmark (EN / ES / PT)**

`slm-lingua-eval` is a headless, offline Linux CLI tool designed to evaluate how Small Language Models (SLMs) handle cross-lingual nuance, false cognates (*falsos cognatos*), and regional dialect shifts across English, Spanish, and Portuguese. 

Instead of relying on heavy cloud APIs or English-centric benchmarks, it pairs lightweight open-source reasoning models (**DeepSeek-R1-Distill**) as automated judges against compact multilingual models (**Qwen2.5**) running locally via Ollama.

---

### Core Research Themes
* **SLM-as-a-Judge Evaluation:** Using structured Pydantic schemas to force small reasoning models into deterministic grading rubrics (accuracy, register, and hallucination detection).
* **DPO Preference Data Curation:** Automatically converting model comparisons into structured `chosen` vs. `rejected` `.jsonl` datasets ready for alignment fine-tuning.
* **Computational Linguistics Edge Cases:** Testing grammatical gender agreement, verb tense nuances, and regional variations (PT-BR vs. PT-PT, ES-LATAM vs. ES-ES).

---

### Systems & Code Optimization Focus
* **Asynchronous Throughput (`asyncio`):** Benchmarks sequential vs. concurrent inference requests (`requests/sec` and `tokens/sec`) against local inference servers.
* **Inter-Annotator Agreement:** Measures alignment between human linguistic grading and automated SLM judges using Cohen's Kappa.
* **100% Offline & Sovereign Stack:** Zero external API keys or third-party model hub dependencies.

---

### Terminal Preview
```bash
\$ slm-lingua-eval run \
    --judge deepseek-r1:1.5b \
    --candidate qwen2.5:3b \
    --dataset data/trilingual_edge_cases.jsonl \
    --concurrency 8
```
