# pipe-slm-guard

**Real-Time Multilingual PII & Tone Guardrail for Unix Pipes (`stdin`/`stdout`)**

`pipe-slm-guard` is a low-latency Linux command-line filter that intercepts text streams in English, Spanish, and Portuguese to redact Personally Identifiable Information (PII) and flag toxic or culturally inappropriate tone before prompts reach downstream models.

Built to run entirely on standard CPUs, it combines deterministic linguistic rules (**spaCy**) with ultra-compact quantized Small Language Models (**Qwen2.5-0.5B**) for fast, offline AI safety middleware.

---

### Core Research Themes
* **Hybrid AI Safety Guardrails:** Cascading architecture that uses fast regex/NER pipelines for known entities (CPFs, IDs, emails, phone numbers) before invoking an SLM for contextual tone and intent classification.
* **Sub-Billion Parameter Inference:** Demonstrating production-grade classification using 0.5B–1.5B parameter models quantized to 4-bit (`GGUF` / `ONNX`).
* **Unix Philosophy Architecture:** Designed as a composable Linux stream filter (`stdin` → `stdout`) that integrates cleanly into existing shell pipelines and logs.

---

### Systems & Code Optimization Focus
* **CPU Latency Profiling:** Benchmarks end-to-end execution time (`ms` per 1,000 tokens) comparing pure rule-based filtering against hybrid SLM inference.
* **Memory Footprint Control:** Tracks peak RSS memory usage (`tracemalloc`) to keep total runtime RAM under 600MB on CPU-only hardware.
* **100% Offline & Sovereign Stack:** Runs locally with zero cloud telemetry or external hub authentication.

---

### Terminal Preview
```bash
\$ cat customer_logs_pt.txt | pipe-slm-guard --lang pt --redact-pii --check-tone
```
