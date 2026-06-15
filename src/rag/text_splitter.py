from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config.settings import CHUNK_OVERLAP, CHUNK_SIZE


def split_documents(documents: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )

    """ Output example:
    [
        Document(
            page_content="First 1000 characters...",
            metadata={"source": "hr_policy_01.md", "domain": "hr"}
        ),
        Document(
            page_content="Characters 900-1900...",
            metadata={"source": "hr_policy_01.md", "domain": "hr"}
        ),
        (...)
    ] """

    
    return splitter.split_documents(documents)
