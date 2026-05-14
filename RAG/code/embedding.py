from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

from config import OLLAMA_EMBEDDING_MODEL, CHROMA_DB_DIR


def get_embeddings():
    return OllamaEmbeddings(model=OLLAMA_EMBEDDING_MODEL)


def load_vector_db():
    return Chroma(
        persist_directory=CHROMA_DB_DIR,
        embedding_function=get_embeddings()
    )


def add_documents_to_vector_db(chunks):
    vector_db = load_vector_db()

    vector_db.add_documents(chunks)
    vector_db.persist()

    return vector_db


def delete_source_from_vector_db(source_id: str):
    vector_db = load_vector_db()

    collection = vector_db._collection

    results = collection.get(
        where={"source_id": source_id}
    )

    ids = results.get("ids", [])

    if ids:
        collection.delete(ids=ids)
        vector_db.persist()

    return len(ids)