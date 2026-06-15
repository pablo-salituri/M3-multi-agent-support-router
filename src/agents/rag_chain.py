from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI

from config.settings import CHAT_MODEL, DEFAULT_TEMPERATURE, RETRIEVER_K
from rag.embeddings import get_embeddings
from rag.vector_store import load_vector_store


# Concatenate docs
def _format_docs(docs: list[Document]) -> str:
    return "\n\n".join(doc.page_content for doc in docs)


# Return a runnable RAG pipeline that can answer questions using retrieved domain knowledge.
def create_rag_chain(domain: str, prompt: ChatPromptTemplate):
    embeddings = get_embeddings()
    vectorstore = load_vector_store(domain, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": RETRIEVER_K})
    llm = ChatOpenAI(model=CHAT_MODEL, temperature=DEFAULT_TEMPERATURE)

    return (
        {"context": retriever | _format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
