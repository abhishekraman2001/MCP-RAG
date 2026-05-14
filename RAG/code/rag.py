from langchain_community.llms import Ollama

from config import OLLAMA_LLM_MODEL, TOP_K, AUTO_SYNC_ON_ASK
from embedding import load_vector_db
from auto_indexer import auto_sync


def get_llm():
    return Ollama(model=OLLAMA_LLM_MODEL)


def build_prompt(context: str, question: str):
    return f"""
You are a secure internal business assistant.

Use only the context below to answer the question.

Rules:
1. Do not guess.
2. Do not use outside knowledge.
3. If answer is not available in the context, say:
   "I do not have enough information in the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""


def ask_question(question: str):
    if AUTO_SYNC_ON_ASK:
        auto_sync()

    vector_db = load_vector_db()

    results = vector_db.similarity_search(
        question,
        k=TOP_K
    )

    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    prompt = build_prompt(context, question)

    llm = get_llm()
    answer = llm.invoke(prompt)

    return {
        "question": question,
        "answer": answer,
        "sources": [
            {
                "source_type": doc.metadata.get("source_type"),
                "file_name": doc.metadata.get("file_name"),
                "page": doc.metadata.get("page"),
                "source_id": doc.metadata.get("source_id"),
                "content": doc.page_content[:300]
            }
            for doc in results
        ]
    }