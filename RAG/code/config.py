import os

OLLAMA_LLM_MODEL = os.getenv("OLLAMA_LLM_MODEL", "secure-rag-assistant")
OLLAMA_EMBEDDING_MODEL = os.getenv("OLLAMA_EMBEDDING_MODEL", "nomic-embed-text")

DATA_DIR = "data"
CHROMA_DB_DIR = "chroma_db"
INDEX_STATE_FILE = "index_state.json"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
TOP_K = 3

AUTO_SYNC_ON_ASK = True ## This is for demo auto synk but same time if need False for schedule job.