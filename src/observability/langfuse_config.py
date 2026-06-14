from dotenv import load_dotenv
from langfuse import get_client
from langfuse.langchain import CallbackHandler

load_dotenv()


def get_langfuse_client():
    return get_client()


def get_callback_handler() -> CallbackHandler:
    return CallbackHandler()


def flush_langfuse() -> None:
    get_client().flush()
