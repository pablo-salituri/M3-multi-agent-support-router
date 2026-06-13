import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from rag.vector_store import all_vector_stores_exist

ERROR_MESSAGE = """ERROR:
Vector stores not found.

Run:

python src/scripts/build_vectorstores.py"""


def main() -> None:
    if not all_vector_stores_exist():
        print(ERROR_MESSAGE)
        sys.exit(1)

    print("All vector stores found. Application ready.")


if __name__ == "__main__":
    main()
