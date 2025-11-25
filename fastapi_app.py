# fastapi_app.py
#
# FastAPI backend for the Research-AI project.
# Currently exposes:
#   - GET  /health    : health check
#   - POST /hello     : simple echo test
#   - POST /rag_query : real RAG endpoint using search_and_answer()

from typing import List, Optional, Any
from fastapi import FastAPI
from pydantic import BaseModel

from rag_query import search_and_answer  # your existing RAG function


# ---------- FastAPI app ----------

app = FastAPI(
    title="Research-AI API",
    description="FastAPI backend for the Research-AI project (RAG over FAISS + Dial).",
    version="0.2.0",
)


# ---------- Existing simple endpoints ----------

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "Research-AI FastAPI backend is running ✅",
    }


class HelloRequest(BaseModel):
    name: str


class HelloResponse(BaseModel):
    message: str


@app.post("/hello", response_model=HelloResponse)
def say_hello(payload: HelloRequest):
    """
    Test endpoint: send {"name": "Sayan"} and get a friendly reply back.
    """
    return HelloResponse(message=f"Hello, {payload.name}! FastAPI is alive 🚀")


# ---------- RAG endpoint models ----------

class ChatTurn(BaseModel):
    role: str            # "user" or "assistant"
    content: str         # message text


class RAGRequest(BaseModel):
    query: str
    chat_history: List[ChatTurn] = []
    author: Optional[str] = None
    category: Optional[str] = None
    year: Optional[str] = None


class Source(BaseModel):
    title: str
    authors: Any             # in your code this is usually a string
    categories: Optional[str] = ""
    index: int
    score: float


class RAGResponse(BaseModel):
    answer: str
    sources: List[Source]


# ---------- Real RAG endpoint ----------

@app.post("/rag_query", response_model=RAGResponse)
def rag_query_endpoint(payload: RAGRequest):
    """
    Main RAG endpoint.

    It wraps your existing search_and_answer() from rag_query.py and exposes it as an API.

    Request JSON example:
    {
      "query": "What is a transformer in deep learning?",
      "chat_history": [
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hello!"}
      ],
      "author": null,
      "category": null,
      "year": null
    }
    """
    # Convert chat history into the format expected by search_and_answer()
    history_for_rag = [
        {"role": turn.role, "content": turn.content}
        for turn in payload.chat_history
    ]

    # Call your existing RAG pipeline
    answer, sources = search_and_answer(
        payload.query,
        chat_history=history_for_rag,
        author=payload.author,
        category=payload.category,
        year=payload.year,
    )

    # Just return what search_and_answer produced
    return RAGResponse(
        answer=answer,
        sources=sources,
    )
