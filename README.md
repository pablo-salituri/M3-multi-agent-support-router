# Multi-Agent Support Router

Multi-agent system that classifies internal support queries (HR, IT, Finance) and routes them to specialized RAG agents. Each agent responds using domain-specific internal documentation retrieved by domain. The entire flow is traced in Langfuse for debugging and monitoring.

The assignment allows delivering a notebook or a multi-file architecture. **This repository uses the multi-file variant**: modular code in `src/` instead of `multi_agent_system.ipynb`, with `src/multi_agent_system.py` as the documented entry point.

---

## General architecture


| Component | Location | Role |
|-----------|----------|------|
| Entry point | `src/multi_agent_system.py` | Documented CLI entry point |
| Orchestrator | `src/agents/orchestrator.py` | Classification + conditional routing |
| Classifier | `src/routing/classifier.py` | LangChain intent chain |
| RAG agents | `src/agents/hr_agent.py`, `it_agent.py`, `finance_agent.py` | Domain-specific responses |
| Vector stores | `vectorstores/{hr,it,finance}/` | Chroma indexes (generated locally) |
| Documents | `data/hr_docs/`, `data/it_docs/`, `data/finance_docs/` | Knowledge base per domain |
| Observability | `src/observability/langfuse_config.py` | Langfuse client + callbacks |
| Test queries | `data/test_queries.json` | 25 queries with expected intent |

---

## Execution flow

1. **Intent classification** — The orchestrator invokes a LangChain chain (`router_prompt` + `ChatOpenAI`) that returns a category: `hr`, `it`, `finance`, `ambiguous`, or `unknown`.

2. **Conditional routing** — Based on the intent, the orchestrator delegates to the corresponding agent or a static fallback message.

3. **Specialized RAG agents** — For `hr`, `it`, or `finance`, the agent runs a retrieval + generation chain: Chroma retriever → domain prompt → LLM. Responses are grounded only in the retrieved context.

4. **Langfuse observability** — Each query generates a trace with classification and agent spans, plus LangChain callbacks that expose LLM calls and retrieval activity.

---

## Installation

Use **Python 3.11+** and run all commands from the **repository root**.

### Clone the repository

```bash
git clone https://github.com/pablo-salituri/M3-multi-agent-support-router.git
cd M3-multi-agent-support-router
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the environment


```bash
source .venv/Scripts/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

Dependencies are listed in `requirements.txt`. Refer to that file for the exact package versions.

---

## `.env` configuration

Edit `.env` with your credentials:

```env
OPENAI_API_KEY=your-key-here
LANGFUSE_PUBLIC_KEY=pk-lf-xxx
LANGFUSE_SECRET_KEY=sk-lf-xxx
LANGFUSE_HOST=https://cloud.langfuse.com
```

| Variable | Usage |
|----------|-------|
| `OPENAI_API_KEY` | Classifier, embeddings, and RAG responses |
| `LANGFUSE_*` | Traces in the Langfuse dashboard |

---

## Building vector stores

Vector indexes are **not versioned**. After cloning the repo, generate them once:

```bash
python src/scripts/build_vectorstores.py
```

The script loads documents from `data/{hr,it,finance}_docs/`, splits them into chunks, and persists Chroma collections in `vectorstores/`. Each domain produces ~150 chunks (minimum required: 50).

Verify that the indexes exist:

```bash
python src/main.py
```

Expected output: `All vector stores found. Application ready.`

---

## Running tests

Validate the classifier against `data/test_queries.json`:

```bash
python src/scripts/test_routing.py
```

---

## Running Langfuse validation

Runs three queries (HR, IT, Finance) with full traces:

```bash
python src/scripts/test_langfuse.py
```

Review traces in your [Langfuse Cloud](https://cloud.langfuse.com) project.

---

## Usage examples

Launch the interactive application (recommended entry point):

```bash
python src/multi_agent_system.py
```

The CLI displays a welcome banner and accepts questions in a continuous loop. Type `exit` or `quit` to close, or press `Ctrl+C`.

Example session:

```
Question:

> How do I reset my corporate password?

Answer:
To reset your corporate password...

---
```

---

## Known limitations

- **IT domain vs Tech:** the code uses the identifier `it` (`it_agent.py`, `data/it_docs/`). It corresponds to the Technology area in the assignment; it was not renamed to preserve the existing architecture.
- **Local vector stores:** must be rebuilt after each clean clone of the repository.
- **API cost:** classification, embeddings, and generation consume OpenAI tokens on each RAG query.
- **Ambiguous/unknown intents:** do not invoke RAG; they return static clarification messages.
- **Router accuracy:** the LLM classifier may fail on edge cases; use `test_routing.py` to measure accuracy.
- **Evaluator (bonus):** not implemented; there is no automatic quality scoring in Langfuse.

---

## Technical Decisions

### Why LangChain

LangChain provides production-grade primitives (prompt templates, retrievers, chained runnables, callbacks) without implementing ad-hoc pipelines. The classifier and each RAG agent are declarative chains (`prompt | llm | parser`), aligned with industry standards and easy to extend.

### Why Chroma

Chroma offers simple local persistence (`persist_directory`), native integration via `langchain-chroma`, and requires no external infrastructure. For a self-contained academic project, an embedded vector store per domain reduces operational complexity compared to managed services.

### Independent vector stores per domain

Each agent (HR, IT, Finance) has its own collection in `vectorstores/{domain}/`. This avoids cross-domain contamination in retrieval, allows scaling or reindexing one domain without affecting others, and reflects the real separation of corporate knowledge bases.

### Routing strategy

An LLM chain classifies intent into five categories. The orchestrator applies conditional routing in Python: three routes to RAG agents, plus static handlers for `ambiguous` and `unknown`. Returning `ambiguous` is preferred over misrouting, reducing incorrectly assigned tickets.

### Chunking configuration

`CHUNK_SIZE=1000`, `CHUNK_OVERLAP=200` (`src/config/settings.py`). Chunks of ~1000 characters balance sufficient context for internal policies and retrieval granularity; overlap preserves continuity between adjacent sections. `RETRIEVER_K=4` limits noise in the prompt.

### Using Langfuse for observability

Langfuse centralizes end-to-end traces: manual spans in the orchestrator (classification, selected agent) plus LangChain's `CallbackHandler` that captures LLM calls and retrieval steps. It allows inspecting misclassifications and retrieved context without custom logging.

---

## Repository structure

```
├── data/
│   ├── hr_docs/           # HR documentation
│   ├── it_docs/           # IT documentation
│   ├── finance_docs/      # Finance documentation
│   └── test_queries.json  # Test queries
├── src/
│   ├── multi_agent_system.py   # Entry point
│   ├── agents/                 # Orchestrator and RAG agents
│   ├── routing/                # Classifier and fallbacks
│   ├── rag/                    # Loaders, embeddings, vector store
│   ├── observability/          # Langfuse
│   ├── prompts/                # Prompts per component
│   ├── config/                 # Centralized settings
│   └── scripts/                # build, test_routing, test_langfuse
├── requirements.txt
├── .env.example
└── README.md
```
