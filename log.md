# AI Engineering Log

## 2027-01-02 — Module 3 Step 3: n8n Workflows (Inquiry Triage Bot)
- **Built:** Connected an n8n AI Agent with Simple Memory + Calculator tool, then built and published a 3-node **Inquiry Triage Bot** (`On form submission` → OpenAI `gpt-4o-mini` classification + draft reply → Google Sheets `Inquiry Tracker`).
- **Caught & Fixed:** Debugged blank columns on live Production URL runs by adding `.replace(/```json|```/g, '').trim()` before `JSON.parse(...)` to strip stray Markdown code fences from LLM output, then re-published and verified end-to-end auto-logging across `Urgent`, `General`, and `Spam` test cases.
- **Backup:** Exported the working workflow JSON to `n8n_workflows/inquiry_triage_bot.json`.
- **Next:** Module 3 — Project 2 (scoping and building a production agent/automation with a 20–50 case eval suite).

## 2027-01-01 — Module 3 Steps 1 & 2: First Python Agent & 20-Case Eval Suite
- **Built:** `agent_basics/first_agent.py` (raw OpenAI Think-Act-Observe agent loop with `get_equipment_limit`, `convert_pressure`, strict `enum` tool schemas, and `max_steps=5` safety brake) and `agent_basics/eval_agent.py` (20-case automated exam across `no_tool`, `single_tool`, `multi_tool`, and `edge_case` using code checks + AI-as-a-Judge, saving results to `eval_results.json`).
- **Caught & Fixed:** First eval run scored 14/20 (70%). Error analysis separated real agent bugs (secretly substituting `50 pa` when asked to convert `50 celsius` to `psi`, and not cleanly refusing `meters`) from 4 overly strict/inaccurate AI Judge fails. Fixed both the system prompt and the judge rubric, then re-ran to hit 20/20 (100%).
- **Next:** Module 3 Step 3 — n8n Workflows.

## 2026-12-25 — Project 1 Shipped & Deployed Live (PlantOps RAG)
- **Built:** FastAPI backend (`api.py`) for the PlantOps RAG app, responsive web UI (`static/index.html`) with inline citations, guardrail badges, local chat history, and custom SVG favicon; wrote `README.md` and deployed live on Render (`https://plantops-rag.onrender.com`).
- **Key lessons:** Resolved `uvicorn` import path and virtualenv issues, fixed `422` JSON validation errors in `/docs`, and configured Render environment variables (`OPENAI_API_KEY`, `PYTHON_VERSION`) and deploy workflows.
- **Next:** Record a 2–3 minute demo video showcasing cited answers and out-of-scope guardrails, and publish a public build write-up.

## 2026-12-25 — Built Core RAG Pipeline from Scratch (Project 1)
- **Built:** Implemented `chunker.py`, `vector_store.py`, and `rag_qa.py` in `project_1_rag_qa/` using Python 3.12 (`uv`), ChromaDB, and `gpt-4o-mini` across 3 plant engineering manuals. Verified source-cited answers (`[boiler_manual.txt, Chunk 0]`), out-of-scope hallucination refusal, and token usage tracking.
- **Key lessons:** Resolved Python 3.15 incompatibility with ChromaDB/NumPy by isolating a Python 3.12 `.venv` via `uv`, and pinned `"tokenizers<1"` to work around the `tokenizers` 1.0 breaking change.
- **Next:** Add `.pdf` ingestion (`pypdf`) and wrap the RAG pipeline in a web UI for live deployment.

## 2026-12-24 — FastAPI Service Wrapper (`POST /convert`)
- **Built:** Created `fastapi_basics/main.py` exposing Tool 1's pressure unit converter (`pa`, `kpa`, `bar`, `psi`) as a `POST /convert` REST endpoint with a Pydantic `ConvertRequest` schema and `HTTPException` (`400`) for unsupported units; verified `200` and `400` responses via OpenAPI `/docs`.
- **Key lessons:** Mapped FastAPI request/response serialization with Pydantic models, path parameters, and strict numeric formatting in response payloads.
- **Next:** Build Project 1 (Document Q&A with RAG from scratch).

## 2026-12-11 — Shipped Tool 3 (AI Report Summarizer)
- **Built:** Implemented `tool_3_ai_summarizer` (`summarizer.py`, `sample_report.txt`, `summary_output.json`, `.env.example`, `README.md`) using the OpenAI Python SDK (`gpt-4o-mini`), `python-dotenv`, Pydantic Structured Outputs (`ReportSummary`), input capping (`MAX_CHARS = 8000`), file/API error handling, and token usage tracking.
- **Key lessons:** Worked with Structured Outputs (`.parsed` vs. `.content`), prompt variable hygiene, and keeping API secrets isolated via `.env` and `.gitignore`.
- **Next:** Wrap a Python tool into a FastAPI endpoint and start Project 1 (RAG).

## 2026-12-09 — Shipped Tool 2 (CSV Data Cleaner & Flagger)
- **Built:** Implemented `tool_2_data_cleaner` (`cleaner.py`, `config.json`, `sample_messy.csv`, `cleaned.csv`, `report.txt`, `README.md`) with blank/duplicate row removal, text normalization, `try/except` numeric validation, config-driven range flagging, CLI file arguments (`sys.argv`), and `FileNotFoundError` handling.
- **Key lessons:** Handled tuple unpacking for threshold ranges, loop control flow on malformed rows (`continue` vs. `break`), file I/O exception boundaries, and empty-config `JSONDecodeError` edge cases.
- **Next:** Build Tool 3 (AI Report Summarizer) and FastAPI basics.

## 2026-12-01 — Shipped Tool 1 (CLI Unit Converter)
- **Built:** Implemented `tool_1_unit_converter` (`converter.py`, `README.md`) covering pressure, flow rate, energy, and temperature conversions with input validation, an interactive `quit` loop, and a `--list` flag.
- **Key lessons:** Structured CLI input parsing and exception boundaries cleanly before numeric casting, and used dictionary membership checks for unit dispatch.
- **Next:** File I/O and CSV data processing for Tool 2.
