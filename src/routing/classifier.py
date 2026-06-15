from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

from config.settings import DEFAULT_TEMPERATURE, ROUTER_MODEL
from prompts.router_prompt import ROUTER_PROMPT

load_dotenv()

VALID_CATEGORIES = frozenset({"hr", "it", "finance", "ambiguous", "unknown"})

# Prompt -> LLM -> Category
_classifier_chain = (
    ROUTER_PROMPT
    | ChatOpenAI(model=ROUTER_MODEL, temperature=DEFAULT_TEMPERATURE)
    | StrOutputParser()
)


def classify_intent(question: str, *, config: dict | None = None) -> str:
    raw = _classifier_chain.invoke({"question": question}, config=config or {}).strip().lower().strip("\"'")
    if raw in VALID_CATEGORIES:
        return raw
    return "unknown"
