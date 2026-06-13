from agents.rag_chain import create_rag_chain
from prompts.finance_prompt import FINANCE_PROMPT

_chain = create_rag_chain("finance", FINANCE_PROMPT)


def invoke(question: str) -> str:
    return _chain.invoke(question)
