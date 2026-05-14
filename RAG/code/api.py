from fastapi import FastAPI
from pydantic import BaseModel

from rag import ask_question
from auto_indexer import auto_sync

app = FastAPI(
    title="Secure Local RAG API",
    version="1.0.0"
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Secure Local RAG API is running"
    }


@app.post("/sync")
def sync_documents():
    result = auto_sync()

    return {
        "status": "success",
        "result": result
    }


@app.post("/ask")
def ask(request: QuestionRequest):
    response = ask_question(request.question)
    return response