from functools import lru_cache
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


@lru_cache(maxsize=1)
def get_embeddings():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

PERSIST_DIR = "chroma_db"


def build_store(chunks, name):
    old = Chroma(
        collection_name=name,
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIR,
    )
    old.delete_collection()
    return Chroma.from_documents(
        chunks,
        get_embeddings(),
        collection_name=name,
        persist_directory=PERSIST_DIR,
    )


def load_store(name):
    return Chroma(
        collection_name=name,
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIR,
    )