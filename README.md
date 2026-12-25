# Applied AI & Python Engineering

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-412991?style=flat-square&logo=openai&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-FF6F00?style=flat-square)
[![Live Demo](https://img.shields.io/badge/Live_Demo-PlantOps_RAG-22c55e?style=flat-square&logo=render&logoColor=white)](https://plantops-rag.onrender.com)

A hands-on portfolio of Python utilities, FastAPI services, and applied LLM systems built from scratch—grounded in real-world chemical and plant engineering workflows.

---

## Featured Project: [PlantOps Assistant](./project_1_rag_qa)

A full-stack **Retrieval-Augmented Generation (RAG)** web app that answers technical questions across chemical plant operations and safety manuals (`.pdf` and `.txt`) with strict source citations and an anti-hallucination guardrail.

> [!NOTE]
> **Live Demo:** [plantops-rag.onrender.com](https://plantops-rag.onrender.com)
> Hosted on Render's free tier—first load after inactivity may take ~50 seconds to wake up.

**Highlights**
- **From-Scratch RAG Pipeline:** Custom `.txt`/`.pdf` chunking (`pypdf`), persistent local ChromaDB embeddings, and deterministic `gpt-4o-mini` generation (`temperature=0`).
- **Verifiable Citations:** Every response cites exact source files and chunk IDs (e.g., `[boiler_manual.txt, Chunk 0]`) alongside an expandable retrieved-sources drawer and token usage counter.
- **Anti-Hallucination Guardrail:** Explicitly refuses out-of-scope questions instead of fabricating answers.
- **Full-Stack Delivery:** FastAPI REST backend serving a responsive dark/light web UI with local chat history.

**Stack:** `Python 3.12` · `FastAPI` · `ChromaDB` · `pypdf` · `OpenAI API` · `HTML / CSS / JS`

---

## All Projects

| Project | Description | Key Concepts & Stack |
| :--- | :--- | :--- |
| [**`project_1_rag_qa/`**](./project_1_rag_qa) | Full-stack Plant Operations & Safety Manual RAG web app | RAG from scratch, ChromaDB, `pypdf`, FastAPI, OpenAI, Render deploy |
| [**`fastapi_basics/`**](./fastapi_basics) | Pressure unit converter exposed as a `POST /convert` REST API | FastAPI, Pydantic validation, `HTTPException`, OpenAPI `/docs` |
| [**`tool_3_ai_summarizer/`**](./tool_3_ai_summarizer) | CLI report summarizer returning validated JSON + token tracking | OpenAI Structured Outputs, Pydantic schemas, `.env` key handling, input capping |
| [**`tool_2_data_cleaner/`**](./tool_2_data_cleaner) | Messy CSV cleaner, normalizer, and range flagger with report export | `csv`, `json` config, deduplication, `try/except` validation, CLI args |
| [**`tool_1_unit_converter/`**](./tool_1_unit_converter) | Engineering CLI unit converter (pressure, flow, energy, temperature) | Input validation, absolute-zero guards, `--list` flag |

---

## Quick Start (Featured App)

```bash
git clone https://github.com/anoy756/ai-engineering-labs.git
cd ai-engineering-labs/project_1_rag_qa
pip install -r requirements.txt
# Add OPENAI_API_KEY=your_key to a local .env file
uvicorn api:app --reload
```

Each project folder includes its own `README.md` with setup steps and usage examples.

---

## Engineering Log

Daily build notes, architecture decisions, and real debugging lessons are documented in [**`log.md`**](./log.md).
