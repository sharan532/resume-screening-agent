import os

import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
EMBED_MODEL = os.getenv("GEMINI_EMBED_MODEL")
CHROMA_PATH = "chroma_db"


def _embed(texts: list[str], task_type: str) -> list[list[float]]:
    result = _client.models.embed_content(
        model=EMBED_MODEL,
        contents=texts,
        config=types.EmbedContentConfig(task_type=task_type),
    )
    return [e.values for e in result.embeddings]


def embed_documents(texts: list[str]) -> list[list[float]]:
    return _embed(texts, "RETRIEVAL_DOCUMENT")


def embed_query(text: str) -> list[float]:
    return _embed([text], "RETRIEVAL_QUERY")[0]


def get_collection(reset: bool = False):
    chroma = chromadb.PersistentClient(path=CHROMA_PATH)
    if reset:
        try:
            chroma.delete_collection("documents")
        except Exception:
            pass
    return chroma.get_or_create_collection(
        "documents", metadata={"hnsw:space": "cosine"}
    )