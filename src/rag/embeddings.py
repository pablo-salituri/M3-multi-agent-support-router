from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

from config.settings import EMBEDDING_MODEL

load_dotenv()


def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(model=EMBEDDING_MODEL)
