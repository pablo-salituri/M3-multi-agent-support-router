from agents.rag_chain import create_rag_chain
from prompts.hr_prompt import HR_PROMPT

_chain = create_rag_chain("hr", HR_PROMPT)


def invoke(question: str, *, config: dict | None = None) -> str:
    return _chain.invoke(question, config=config or {})
