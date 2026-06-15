import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config.settings import PROJECT_ROOT
from routing.classifier import classify_intent


def load_test_cases() -> list[dict]:
    path = PROJECT_ROOT / "data" / "test_queries.json"
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def main() -> None:
    # parser = argparse.ArgumentParser(
    #     description="Validate routing classifier against test dataset."
    # )
    # parser.add_argument(
    #     "--detailed",
    #     action="store_true",
    #     help="Also run orchestrator.invoke() and print the final response",
    # )
    # args = parser.parse_args()

    # orchestrator = None
    # if args.detailed:
    #     from agents import orchestrator as orchestrator_module
    #
    #     orchestrator = orchestrator_module

    passed = 0
    failed = 0

    for case in load_test_cases():
        question = case["question"]
        expected = case["expected_intent"]
        predicted = classify_intent(question)

        if predicted == expected:
            passed += 1
            status = "PASS"
        else:
            failed += 1
            status = "FAIL"

        print(f"{status} | expected={expected} | predicted={predicted}")

        # if args.detailed and orchestrator is not None:
        #     response = orchestrator.invoke(question)
        #     print(f"  Response: {response}")

    total = passed + failed
    accuracy = (passed / total * 100) if total else 0.0

    print()
    print(f"Total Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Accuracy: {accuracy:.0f}%")


if __name__ == "__main__":
    main()