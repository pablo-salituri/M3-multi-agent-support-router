from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
EMBEDDING_MODEL = "text-embedding-3-small"
CHAT_MODEL = "gpt-4o-mini"
ROUTER_MODEL = "gpt-4o-mini"
DEFAULT_TEMPERATURE = 0
RETRIEVER_K = 4
VECTORSTORE_DIRECTORY = PROJECT_ROOT / "vectorstores"
SUPPORTED_DOMAINS = ["hr", "it", "finance"]

DOMAIN_DATA_DIRS: dict[str, Path] = {
    "hr": PROJECT_ROOT / "data" / "hr_docs",
    "it": PROJECT_ROOT / "data" / "it_docs",
    "finance": PROJECT_ROOT / "data" / "finance_docs",
}
