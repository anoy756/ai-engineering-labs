# PlantOps Assistant — Operations & Safety Manual RAG

A full-stack Retrieval-Augmented Generation (RAG) web app that answers technical questions across chemical plant operations and safety manuals (`.pdf` and `.txt`) with strict inline source citations and an out-of-scope anti-hallucination guardrail.

**Live Demo:** [https://plantops-rag.onrender.com](https://plantops-rag.onrender.com) *(hosted on Render's free tier; first load after inactivity may take ~50s)*

---

## Features
- **From-Scratch RAG Pipeline:** Custom text/PDF chunker (`pypdf`, 400-char chunks with 50-char overlap), local ChromaDB vector store, and `gpt-4o-mini` grounded generation (`temperature=0`).
- **Strict Citations & Verification:** Every answer cites the exact manual and chunk (e.g., `[boiler_manual.txt, Chunk 0]`) with an expandable Retrieved Sources drawer and token usage tracker.
- **Anti-Hallucination Guardrail:** Explicitly refuses out-of-scope questions (`"I don't know based on the provided documents."`) instead of guessing.
- **Modern Web UI:** FastAPI backend serving a responsive, Gemini/ChatGPT-style single-file interface with dark/light mode and local chat history.

## Architecture
```text
Browser UI (static/index.html) ──► FastAPI (api.py) ──► RAG Engine (rag_qa.py)
                                                            ├── Chunker (chunker.py)
                                                            └── Vector DB (vector_store.py / ChromaDB)
```

## Project Files
- `api.py` — FastAPI backend serving the UI and RAG endpoints (`GET /`, `GET /docs-list`, `POST /ask`)
- `rag_qa.py` — Context retrieval, grounded prompt, and OpenAI generation (also runnable as a CLI)
- `chunker.py` — `.txt` and `.pdf` loader and sliding-window text chunker
- `vector_store.py` — Builds/loads the local persistent ChromaDB collection (`chroma_db/`)
- `static/index.html` — Single-file frontend UI with citations, guardrail badges, and chat history
- `docs/` — Sample plant manuals (`Distillation Column T-401 Operations & Safety Manual.pdf`, `acid_safety.txt`, `boiler_manual.txt`, `pump_sop.txt`)
- `requirements.txt` — Python dependencies

## Run Locally

### Prerequisites
- Python **3.12** (recommended for ChromaDB compatibility)
- An OpenAI API key

### Setup
```bash
cd project_1_rag_qa
python -m venv .venv
# Activate your virtual environment, then install dependencies:
pip install -r requirements.txt
```

Create a `.env` file inside `project_1_rag_qa/`:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Start the Web App
```bash
uvicorn api:app --reload
```
Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser (interactive Swagger docs are available at `/docs`).

### Or Run in CLI Mode
```bash
python rag_qa.py
```

## Example Queries
- **Grounded (in-scope):** *"What gloves do I need for sulfuric acid?"* → returns a cited answer from `acid_safety.txt`.
- **Guardrail (out-of-scope):** *"Who won the World Cup in 2022?"* → returns `"I don't know based on the provided documents."`
