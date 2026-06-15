from langchain_community.document_loaders import TextLoader
from langchain_core.documents import Document

from config.settings import DOMAIN_DATA_DIRS, SUPPORTED_DOMAINS

SUPPORTED_EXTENSIONS = {".md", ".txt"}


# Upload text documents from a specific domain from its folder in data/.
def load_domain_documents(domain: str) -> list[Document]:
    if domain not in SUPPORTED_DOMAINS:
        raise ValueError(f"Unsupported domain: {domain}")

    data_dir = DOMAIN_DATA_DIRS[domain]
    documents: list[Document] = []

    if not data_dir.exists():
        return documents

    for file_path in sorted(data_dir.rglob("*")):
        if not file_path.is_file() or file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        # Load the file as LangChain Document objects, enrich them with metadata, and add them to the domain collection.
        loader = TextLoader(str(file_path), encoding="utf-8")
        for doc in loader.load():
            doc.metadata["source"] = str(file_path)
            doc.metadata["domain"] = domain
            documents.append(doc)

    """ Output example:
    [
        Document(
            page_content="Employees are entitled to 20 vacation days per year.",
            metadata={
                "source": "data/hr_docs/hr_policy_01.md",
                "domain": "hr"
            }
        ),
        (...)
    ] """

    return documents