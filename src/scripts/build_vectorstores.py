import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config.settings import SUPPORTED_DOMAINS
from rag.document_loader import load_domain_documents
from rag.embeddings import get_embeddings
from rag.text_splitter import split_documents
from rag.vector_store import build_vector_store


def main() -> None:
    embeddings = get_embeddings()
    summary: list[str] = []

    for domain in SUPPORTED_DOMAINS:
        documents = load_domain_documents(domain)
        if not documents:
            print(f"WARNING: No documents found for domain '{domain}'.")
        chunks = split_documents(documents)
        build_vector_store(domain, chunks, embeddings)
        summary.append(f"  {domain}: {len(documents)} docs -> {len(chunks)} chunks")

    print("Vector stores built successfully.")
    print("Summary:")
    print("\n".join(summary))


if __name__ == "__main__":
    main()
