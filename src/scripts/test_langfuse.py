import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agents import orchestrator
from observability.langfuse_config import flush_langfuse

_TEST_QUERIES = [
    ("HR", "How many vacation days do I accrue per year?"),
    ("IT", "How do I reset my corporate password?"),
    ("Finance", "How do I submit an expense report for a business trip?"),
]


def main() -> None:
    for label, question in _TEST_QUERIES:
        response = orchestrator.invoke(question)
        print(f"[{label}] Query executed successfully.")
        print(f"  Question: {question}")
        print(f"  Response: {response[:120]}{'...' if len(response) > 120 else ''}")

    flush_langfuse()
    print()
    print("All Langfuse test queries executed successfully.")
    print("Inspect traces in your Langfuse dashboard.")


if __name__ == "__main__":
    main()
