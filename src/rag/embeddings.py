from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

from config.settings import EMBEDDING_MODEL

load_dotenv()

# Create and configure the OpenAI embeddings model that will be used.

def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(model=EMBEDDING_MODEL)
