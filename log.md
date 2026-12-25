# AI Engineering Learning Log

## 2026-12-01 — Shipped Tool 1 (CLI Unit Converter)
- **Built:** Finished and pushed `tool_1_unit_converter` (`converter.py` + `README.md`) with Pressure, Flow Rate, Energy, and Temperature conversions, input validation, a `quit` loop, and the `--list` flag.
- **What tripped me up:** Putting `return` above `print()`, calling `conversion()` outside `try:`, using `==` instead of `in` for dictionary checks, and checking `"quit"` before `float()`.
- **Next:** APIs & JSON (`requests` quickstart + calling 1 free public API), then CS50P Lecture 6 (File I/O) for Tool 2.

## 2026-12-09 — Shipped Tool 2 (CSV Data Cleaner & Flagger)
- **Built:** Finished and pushed `tool_2_data_cleaner` (`cleaner.py`, `config.json`, `sample_messy.csv`, `cleaned.csv`, `report.txt`, and `README.md`) with blank/duplicate row removal, text normalization, `try/except` price validation, `config.json` range flagging, CLI filename argument (`sys.argv`), and `FileNotFoundError` handling.
- **What tripped me up:** Comparing a `float` to a tuple from `SAFE_RANGES.values()`, using `break` instead of `continue` in `except ValueError:`, indexing a string inside the `report.txt` loop (`IteIteIte`), placing `try:` inside `with open(...)`, and an empty `config.json` causing `JSONDecodeError`.
- **Next:** FastAPI basics (wrapping a tool into a local endpoint) and starting Tool 3 (AI Report Summarizer).

## 2026-12-11 — Shipped Tool 3 (AI Report Summarizer)
- **Built:** Finished and pushed `tool_3_ai_summarizer` (`summarizer.py`, `sample_report.txt`, `summary_output.json`, `.env.example`, and `README.md`) using the OpenAI Python SDK (`gpt-4o-mini`), `python-dotenv`, Pydantic Structured Outputs (`ReportSummary`), input length capping (`MAX_CHARS = 8000`), empty/missing-file guards, API error handling, and token usage tracking.
- **What tripped me up:** Understanding `.parsed` vs `.content`, avoiding quote clashes inside f-strings (`f'...'` with `"""`), passing `{text}` instead of `{filename}` into the prompt, and making sure `.env` stayed ignored by Git.
- **Next:** FastAPI basics (wrapping a tool into a local endpoint) and starting Project 1 (Document Q&A with RAG from scratch).

## 2026-12-24 — Completed FastAPI Basics (Wrapped Tool 1 into POST /convert)
- **Built:** Created `fastapi_basics/main.py` wrapping Tool 1's pressure unit converter (`pa`, `kpa`, `bar`, `psi`) into a working local FastAPI `POST /convert` endpoint using a Pydantic `ConvertRequest` model and `HTTPException` (`400`) for unsupported units, then tested both valid (`200`) and invalid (`400`) requests live in `/docs`.
- **What tripped me up:** Connecting the big picture of how FastAPI creates URLs for Python code and packs/unpacks JSON automatically, understanding path parameters (`{book_id}`), and fixing an f-string formatting syntax error (`{round(result:.5f)}` → `{result:.5f}`).
- **Next:** Start Project 1 (Document Q&A with RAG from scratch) and keep updating `log.md` daily.

## 2026-12-25 — Built Core RAG Pipeline from Scratch (Project 1)
- **Built:** Completed `chunker.py`, `vector_store.py`, and `rag_qa.py` in `project_1_rag_qa/` using Python 3.12 (`uv`), ChromaDB, and `gpt-4o-mini` on 3 plant engineering manuals. Verified cited answers (`[boiler_manual.txt, Chunk 0]`), hallucination refusal on out-of-docs questions, and token usage tracking.
- **What tripped me up:** Python 3.15 incompatibility with ChromaDB/NumPy (fixed by creating a Python 3.12 `.venv` with `uv`), the `tokenizers` 1.0 breaking change (fixed with `"tokenizers<1"`), and running from the wrong folder in the terminal.
- **Next:** Add PDF support (`pypdf`) and wrap the RAG engine in a Streamlit UI for free deployment.

## Dec 25, 2026 — Project 1 Shipped & Deployed Live
- **What I did:** Built the FastAPI bridge (`api.py`) for the PlantOps RAG app, created a Gemini/ChatGPT-style UI (`static/index.html`) with inline citations, guardrail badges, local chat history, and a custom SVG favicon, wrote `README.md`, and deployed it live on Render (`https://plantops-rag.onrender.com`).
- **What tripped me up / learned:** Hit module-not-found errors from running `uvicorn` outside `project_1_rag_qa` and outside the Python 3.12 `.venv`, fixed a `422` JSON syntax error in `/docs`, learned how Render maps `Key`/`Value` environment variables (`OPENAI_API_KEY`, `PYTHON_VERSION`), and figured out how to check/trigger new deploys on Render.
- **What's next:** Record a 2–3 minute demo video of the live app (grounded citation + out-of-scope guardrail) and publish my first public build post to finish Polish & Proof Week.