# Applied AI & Python Projects

A collection of small Python utilities, FastAPI services, and applied LLM tools.

## Featured Project

### [PlantOps Assistant (`project_1_rag_qa/`)](./project_1_rag_qa)
A full-stack Retrieval-Augmented Generation (RAG) web app that answers technical questions across plant operations and safety manuals (`.pdf` and `.txt`) with inline source citations and an out-of-scope refusal guardrail.

- **Live Demo:** [plantops-rag.onrender.com](https://plantops-rag.onrender.com) *(hosted on Render's free tier; first load after inactivity may take ~50s)*
- **Stack:** Python 3.12, FastAPI, ChromaDB, `pypdf`, OpenAI `gpt-4o-mini`, HTML/CSS/JS

## Other Projects

- **[`tool_1_unit_converter/`](./tool_1_unit_converter)** — CLI unit converter for pressure, temperature, flow rate, and energy with input validation and a `--list` flag.
- **[`tool_2_data_cleaner/`](./tool_2_data_cleaner)** — CSV cleaner and range flagger with JSON config support, duplicate/blank removal, and summary report export.
- **[`tool_3_ai_summarizer/`](./tool_3_ai_summarizer)** — Report summarizer that calls the OpenAI API and returns structured JSON outputs via Pydantic.
- **[`fastapi_basics/`](./fastapi_basics)** — Introductory FastAPI service wrapping the Tool 1 pressure converter into a web endpoint.

## Notes
Each project folder contains its own `README.md` and setup instructions. Development notes are kept in [`log.md`](./log.md).