
"""Evaluate AI and keyword classifiers on 40 held-out requests."""

import argparse
import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

from joblib import load
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_recall_fscore_support,
)

from classifier import CATEGORIES, ai_classify, keyword_classify

ROOT = Path(__file__).resolve().parent


def read_csv(path):
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not {"description", "category"}.issubset(reader.fieldnames or []):
            raise ValueError(
                f"{path}: CSV requires description and category columns"
            )
        rows = list(reader)

    for number, row in enumerate(rows, start=2):
        if (
            not row["description"]
            or not row["description"].strip()
            or row["category"] not in CATEGORIES
        ):
            raise ValueError(f"Invalid data at {path}, line {number}")

    return rows


def normalize(text):
    return " ".join(re.findall(r"\w+", text.casefold()))


def check_separation(training, testing):
    train_text = {normalize(row["description"]) for row in training}
    test_text = [normalize(row["description"]) for row in testing]

    if len(test_text) != len(set(test_text)):
        raise ValueError("Duplicate descriptions within test data")

    overlap = train_text.intersection(test_text)
    if overlap:
        raise ValueError(
            f"Data leakage: {len(overlap)} test descriptions "
            "also appear in training data"
        )

    print("Exact/normalized training-test overlap: NONE")
    print(
        "Manual review of paraphrases, tuning data and "
        "model provenance is still required."
    )


def evaluate(name, expected, predicted):
    accuracy = accuracy_score(expected, predicted)
    matrix = confusion_matrix(
        expected, predicted, labels=CATEGORIES
    )

    precision, recall, f1, support = (
        precision_recall_fscore_support(
            expected,
            predicted,
            labels=CATEGORIES,
            zero_division=0,
        )
    )

    print(f"\n=== {name} ===")
    print(f"Overall accuracy: {sum(a == b for a, b in zip(expected, predicted))}/"
          f"{len(expected)} ({accuracy:.1%})")

    print("\nCategory     Correct   Precision   Recall   F1")
    category_passes = []

    for i, category in enumerate(CATEGORIES):
        correct = matrix[i, i]
        total = support[i]
        passed = total == 10 and correct >= 8
        category_passes.append(passed)

        print(
            f"{category:12} {correct:2}/{total:<3} "
            f"{precision[i]:9.1%} "
            f"{recall[i]:8.1%} "
            f"{f1[i]:7.1%}"
        )

    print("\nConfusion matrix (actual rows, predicted columns)")
    print("Order:", ", ".join(CATEGORIES))
    for category, row in zip(CATEGORIES, matrix):
        print(f"{category:10}", " ".join(f"{v:4}" for v in row))

    passed = (
        accuracy >= 0.80
        and all(category_passes)
    )
    print("\nAcceptance criteria:", "PASS" if passed else "FAIL")
    return passed, accuracy


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", type=Path, required=True)
    parser.add_argument("--train", type=Path, required=True)
    parser.add_argument(
        "--model",
        type=Path,
        default=ROOT / "instance" / "classifier.joblib",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "evaluation_results.csv",
    )
    args = parser.parse_args()

    testing = read_csv(args.test)
    training = read_csv(args.train)

    if len(testing) != 40:
        raise ValueError("Exactly 40 test requests are required")

    counts = Counter(row["category"] for row in testing)
    if any(counts[c] != 10 for c in CATEGORIES):
        raise ValueError("Exactly 10 requests per category are required")

    check_separation(training, testing)

    if not args.model.is_file():
        raise FileNotFoundError(
            f"Trained AI model missing: {args.model}"
        )

    model = load(args.model)  # Only load models created by your team.
    if set(model.classes_) != set(CATEGORIES):
        raise ValueError("AI model categories do not match")

    expected = [row["category"] for row in testing]
    ai_predictions = [
        ai_classify(model, row["description"])
        for row in testing
    ]
    baseline_predictions = [
        keyword_classify(row["description"])
        for row in testing
    ]

    results = []
    for i, row in enumerate(testing):
        results.append({
            "request_id": i + 1,
            "description": row["description"],
            "expected_category": row["category"],
            "ai_prediction": ai_predictions[i],
            "baseline_prediction": baseline_predictions[i],
            "ai_correct": ai_predictions[i] == expected[i],
            "baseline_correct": baseline_predictions[i] == expected[i],
        })

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open(
        "w", encoding="utf-8", newline=""
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=list(results[0].keys())
        )
        writer.writeheader()
        writer.writerows(results)

    print("Training SHA-256:",
          hashlib.sha256(args.train.read_bytes()).hexdigest())
    print("Test SHA-256:",
          hashlib.sha256(args.test.read_bytes()).hexdigest())

    ai_pass, ai_accuracy = evaluate(
        "AI CLASSIFIER", expected, ai_predictions
    )
    baseline_pass, baseline_accuracy = evaluate(
        "KEYWORD BASELINE", expected, baseline_predictions
    )

    print("\n=== MISCLASSIFICATIONS ===")
    for row in results:
        if not row["ai_correct"] or not row["baseline_correct"]:
            print(
                f"Request {row['request_id']}: "
                f"Expected={row['expected_category']}, "
                f"AI={row['ai_prediction']}, "
                f"Baseline={row['baseline_prediction']}"
            )

    print("\n=== PROVISIONAL RECOMMENDATION ===")
    if ai_pass and ai_accuracy > baseline_accuracy:
        print(
            "AI is a provisional candidate, subject to "
            "data-leakage review and remaining acceptance checks."
        )
    else:
        print(
            "Retain keyword baseline pending further "
            "AI improvements and acceptance checks."
        )

    print(f"\nDetailed results saved to: {args.output}")


if __name__ == "__main__":
    main()
