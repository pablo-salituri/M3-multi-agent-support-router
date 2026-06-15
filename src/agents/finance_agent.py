from agents.rag_chain import create_rag_chain
from prompts.finance_prompt import FINANCE_PROMPT

_chain = create_rag_chain("finance", FINANCE_PROMPT)


# Return answer for given query. Chain is the pipeline, whereas is the method that returns the response.
def invoke(question: str, *, config: dict | None = None) -> str:
    return _chain.invoke(question, config=config or {})
