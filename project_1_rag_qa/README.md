# PlantOps Assistant — Operations & Safety Manual RAG

A full-stack Retrieval-Augmented Generation (RAG) web app that answers technical questions across chemical plant operations and safety manuals (`.pdf` and `.txt`) with strict inline source citations and an out-of-scope anti-hallucination guardrail.

**Live Demo:** [https://plantops-rag.onrender.com](https://plantops-rag.onrender.com)

---

## Features
- **From-Scratch RAG Pipeline:** Custom text/PDF chunker (`pypdf`), local ChromaDB vector embeddings, and `gpt-4o-mini` grounded generation (`temperature=0`).
- **Strict Citations & Verification:** Every answer cites the exact manual and chunk (e.g., `[boiler_manual.txt, Chunk 0]`) with an expandable Retrieved Sources drawer and token usage tracker.
- **Anti-Hallucination Guardrail:** Explicitly refuses out-of-scope questions (`"I don't know based on the provided documents."`) instead of guessing.
- **Modern Web UI:** FastAPI backend serving a responsive, Gemini/ChatGPT-style single-file interface with dark/light mode and local chat history.

## Architecture
```text
Browser UI (static/index.html) ──► FastAPI (api.py) ──► RAG Engine (rag_qa.py)
                                                            ├── Chunker (chunker.py)
                                                            └── Vector DB (vector_store.py / ChromaDB)