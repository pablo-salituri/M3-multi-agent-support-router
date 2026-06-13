from agents.rag_chain import create_rag_chain
from prompts.it_prompt import IT_PROMPT

_chain = create_rag_chain("it", IT_PROMPT)


def invoke(question: str) -> str:
    return _chain.invoke(question)
