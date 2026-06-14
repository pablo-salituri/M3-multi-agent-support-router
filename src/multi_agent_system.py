"""Documented entry point for the multi-agent support router.

This module delegates all routing and RAG logic to the existing orchestrator.
Run from the repository root:

    python src/multi_agent_system.py "How do I reset my corporate password?"
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from agents import orchestrator
from rag.vector_store import all_vector_stores_exist

VECTORSTORE_ERROR = """ERROR: Vector stores not found.

Run:

python src/scripts/build_vectorstores.py"""


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Multi-agent support router: classify intent and route to specialized RAG agents.",
    )
    parser.add_argument(
        "question",
        nargs="?",
        default="How many vacation days do I accrue per year?",
        help="User question to route and answer",
    )
    args = parser.parse_args()

    if not all_vector_stores_exist():
        print(VECTORSTORE_ERROR)
        sys.exit(1)

    response = orchestrator.invoke(args.question)
    print(response)


if __name__ == "__main__":
    main()
