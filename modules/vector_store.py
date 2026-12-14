import os
import chromadb
from sentence_transformers import SentenceTransformer

DB_DIR = os.getenv("CHROMA_DIR", "data/chroma")
EMBED_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

_client = None
_model = None

def get_client():
    global _client
    if _client is None:
        os.makedirs(DB_DIR, exist_ok=True)
        _client = chromadb.PersistentClient(path=DB_DIR)
    return _client

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBED_MODEL)
    return _model

def get_collection(project):
    safe = "".join(c.lower() if c.isalnum() else "-" for c in project).strip("-")[:40]
    safe = safe or "default-project"
    return get_client().get_or_create_collection(
        name=f"project-{safe}",
        metadata={"hnsw:space": "cosine"}
    )

def embed(texts):
    vectors = get_model().encode(texts, normalize_embeddings=True)
    return vectors.tolist()
