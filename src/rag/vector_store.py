from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings

from config.settings import SUPPORTED_DOMAINS, VECTORSTORE_DIRECTORY


def get_vectorstore_path(domain: str) -> Path:
    return VECTORSTORE_DIRECTORY / domain


def vector_store_exists(domain: str) -> bool:
    path = get_vectorstore_path(domain)
    if not path.is_dir():
        return False
    return (path / "chroma.sqlite3").exists()


def all_vector_stores_exist() -> bool:
    return all(vector_store_exists(domain) for domain in SUPPORTED_DOMAINS)


def missing_vector_stores() -> list[str]:
    return [domain for domain in SUPPORTED_DOMAINS if not vector_store_exists(domain)]


# Creates and persists a Chroma vector store from document chunks and their embeddings, with indexes and metadata.
def build_vector_store(
    domain: str,
    chunks: list[Document],
    embeddings: OpenAIEmbeddings,
) -> Chroma:
    path = get_vectorstore_path(domain)
    path.mkdir(parents=True, exist_ok=True)

    return Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(path),
    )


def load_vector_store(domain: str, embeddings: OpenAIEmbeddings) -> Chroma:
    return Chroma(
        persist_directory=str(get_vectorstore_path(domain)),
        embedding_function=embeddings,
    )
