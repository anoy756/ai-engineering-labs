import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from vector_store import build_vector_store
from rag_qa import ask_rag

app = FastAPI(title="Plant Operations & Safety Manual RAG API")

# Allows your UI to talk to FastAPI without browser CORS errors
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Build/load ChromaDB ONCE when the server starts
collection = build_vector_store()


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def serve_ui():
    ui_path = os.path.join("static", "index.html")
    if os.path.exists(ui_path):
        return FileResponse(ui_path)
    return {"status": "RAG API is running! Add static/index.html to load the UI."}


@app.get("/docs-list")
def list_documents():
    docs = sorted(f for f in os.listdir("docs") if f.endswith((".txt", ".pdf")))
    return {"documents": docs}


@app.post("/ask")
def ask_question(payload: QuestionRequest):
    question = payload.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    answer, sources, tokens = ask_rag(collection, question)
    return {
        "answer": answer,
        "sources": sources,
        "tokens": tokens,
    }