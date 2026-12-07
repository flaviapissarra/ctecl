# trilingual-hybrid-search

**Offline Cross-Lingual Hybrid Vector Search CLI (EN / ES / PT)**

`trilingual-hybrid-search` is a headless, Linux-terminal retrieval engine designed to search across English, Spanish, and Portuguese corpora without external cloud APIs or third-party model hub accounts. 

Instead of relying solely on dense semantic search—which often misses exact verb conjugations, gendered nouns, and regional terminology—it combines dense embeddings and sparse lexical weights from **BAAI's `bge-m3`** encoder inside a local **Qdrant** storage engine via **ONNX Runtime**.

---

### Core Research Themes
* **Hybrid Retrieval & Reciprocal Rank Fusion (RRF):** Merging dense vector similarity with sparse lexical matching to handle rich Romance-language morphology and exact domain terms.
* **Cross-Lingual Embeddings:** Querying Portuguese or Spanish technical documents directly in English (and vice versa) within a unified vector space.
* **Sovereign & Local-First AI:** Built around open-source Chinese encoder architecture (`BAAI/bge-m3`) running via `FastEmbed` and local disk-mode Qdrant—zero Docker daemons or cloud keys required.

---

### Systems & Code Optimization Focus
* **Scalar Vector Quantization (`int8`):** Benchmarks `float32` vs. `int8` quantized collections to demonstrate RAM and disk footprint reduction with minimal retrieval loss.
* **Latency & Retrieval Quality:** Tracks `p95` search latency (`ms`) alongside **MRR@5 (Mean Reciprocal Rank)** across a curated trilingual test set.
* **ONNX CPU Acceleration:** Optimized for fast local execution on standard Linux CPU hardware.

---

### Terminal Preview
```bash
\(trilingual-hybrid-search ingest --input data/corpus_sample.jsonl --quantize int8\) trilingual-hybrid-search search --lang pt,es "data privacy compliance rules" --top-k 5
```
