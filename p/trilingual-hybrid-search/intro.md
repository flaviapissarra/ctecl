# Trilingual Hybrid Search 🔍🌐

A lightweight, local-first hybrid search engine supporting **English (EN)**, **Spanish (ES)**, and **Portuguese (PT)**. Powered by **BGE-M3** (via FastEmbed/ONNX with zero Hugging Face runtime dependencies) and **Qdrant** local disk storage.

## ✨ Features

- **Trilingual Retrieval:** Seamless semantic and lexical matching across English, Spanish, and Portuguese documents.
- **Zero-HF Runtime:** Generates dense and sparse embeddings locally using `FastEmbed` and `ONNX`.
- **Local Vector Storage:** Persists hybrid collections directly to disk via `qdrant-client` (no external server or Docker required for the demo).
- **Rich CLI & Benchmarks:** Built-in terminal commands to ingest data, query the index, and measure `p95` latency, RAM consumption, and `MRR@5`.
- **Offline Demo Ready:** Includes a bundled sample corpus (`corpus_sample.jsonl`) of 50–100 multilingual documents.

## 📁 Project Structure

```text
trilingual-hybrid-search/
├── .github/workflows/ci.yml   # Runs ruff (linter) + pytest automatically on push
├── data/
│   └── corpus_sample.jsonl    # 50–100 local EN/ES/PT documents (bundled for offline demo)
├── src/hybrid_search/
│   ├── __init__.py
│   ├── cli.py                 # Terminal commands (ingest, search, benchmark)
│   ├── embedder.py            # Loads BGE-M3 via FastEmbed/ONNX (zero Hugging Face)
│   ├── store.py               # Manages local Qdrant disk storage & hybrid collections
│   └── metrics.py             # Calculates latency (p95), RAM usage, and MRR@5
├── tests/
│   └── test_search.py         # Unit tests using small mock vectors
├── Makefile                   # Shortcuts: make setup, make demo, make benchmark
└── pyproject.toml             # Dependencies (fastembed, qdrant-client, typer, rich)
```

## 🚀 Quickstart

### 1. Setup

Clone the repository and install dependencies using the `Makefile` (or directly via `pip`):

```bash
git clone https://github.com
cd trilingual-hybrid-search
make setup
```

*(Alternatively: `pip install -e ".[dev]"`)*

### 2. Run the Offline Demo

Ingest the bundled trilingual sample dataset and run sample queries:

```bash
make demo
```

### 3. Run Benchmarks

Evaluate retrieval quality (`MRR@5`), `p95` query latency, and memory footprint:

```bash
make benchmark
```

## 💻 CLI Usage

You can interact directly with the CLI built with `Typer` and `Rich`:

```bash
# Ingest a custom JSONL corpus into local Qdrant storage
hybrid-search ingest --input data/corpus_sample.jsonl

# Search across EN, ES, and PT documents
hybrid-search search "como configurar busca híbrida local" --top-k 5

# Run performance and accuracy metrics
hybrid-search benchmark --queries data/eval_queries.jsonl
```

## 🧪 Testing & CI

This project uses `ruff` for linting/formatting and `pytest` for unit testing with lightweight mock vectors (no heavy model downloads required in CI):

```bash
ruff check .
pytest
```

Every push triggers `.github/workflows/ci.yml` automatically.

## 🛠️ Tech Stack

- **Embeddings:** [FastEmbed](https://github.com) (`BAAI/bge-m3` via ONNX Runtime)
- **Vector Database:** [Qdrant](https://qdrant.tech) (Local Disk Mode)
- **CLI & UI:** [Typer](https://tiangolo.com) & [Rich](https://github.com)
- **Tooling:** Ruff, Pytest, `pyproject.toml`

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
