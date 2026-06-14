"""Interactive CLI entry point for the multi-agent support router."""

import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from agents import orchestrator
from rag.vector_store import all_vector_stores_exist

BANNER = """
==================================================
Multi-Agent Support Router
==================================================

Classifies support questions and routes them to specialized HR, IT, or Finance RAG agents.

Domains:
  * HR
  * IT
  * Finance

Type your question and press Enter.
Type 'exit' or 'quit' to close the application.
"""

VECTORSTORE_ERROR = """ERROR: Vector stores not found.

Run:

python src/scripts/build_vectorstores.py"""

EXIT_COMMANDS = frozenset({"exit", "quit"})
GOODBYE_MESSAGE = "\nGoodbye! Thanks for using Multi-Agent Support Router."


class Spinner:
    """Lightweight terminal spinner (dependency-free)."""

    _FRAMES = ("|", "/", "-", "\\")

    def __init__(self, message: str = "Processing...") -> None:
        self.message = message
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    def __enter__(self) -> "Spinner":
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
        return self

    def __exit__(self, *_args: object) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join()
        sys.stdout.write("\r" + " " * (len(self.message) + 4) + "\r")
        sys.stdout.flush()

    def _run(self) -> None:
        index = 0
        while not self._stop.is_set():
            frame = self._FRAMES[index % len(self._FRAMES)]
            sys.stdout.write(f"\r{frame} {self.message}")
            sys.stdout.flush()
            index += 1
            time.sleep(0.1)


def _print_banner() -> None:
    print(BANNER)


def _process_question(question: str) -> str:
    with Spinner():
        return orchestrator.invoke(question)


def main() -> None:
    if not all_vector_stores_exist():
        print(VECTORSTORE_ERROR)
        sys.exit(1)

    _print_banner()

    try:
        while True:
            print("\nQuestion:\n")
            try:
                question = input("> ").strip()
            except EOFError:
                print(GOODBYE_MESSAGE)
                break

            if not question:
                print("Please enter a question.")
                continue

            if question.lower() in EXIT_COMMANDS:
                print(GOODBYE_MESSAGE)
                break

            print()
            try:
                response = _process_question(question)
                print(f"Answer:\n{response}")
            except Exception as exc:
                print(
                    "Error: An unexpected error occurred while processing your question.\n"
                    f"{exc}"
                )

            print("\n---")
    except KeyboardInterrupt:
        print(GOODBYE_MESSAGE)


if __name__ == "__main__":
    main()
