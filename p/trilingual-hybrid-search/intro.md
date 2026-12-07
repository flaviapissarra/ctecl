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
