"""Command-line customer feedback collection and reporting tool.

Uses only the Python standard library. Customer records are written to a CSV file.
"""

from __future__ import annotations

import argparse
import csv
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from statistics import mean
from typing import Iterable


@dataclass
class Feedback:
    name: str
    rating: int
    comment: str
    category: str


def categorize_rating(rating: int) -> str:
    """Map a validated 1–5 rating to a simple sentiment category."""
    if not 1 <= rating <= 5:
        raise ValueError("Rating must be between 1 and 5.")
    if rating >= 4:
        return "Positive"
    if rating == 3:
        return "Neutral"
    return "Negative"


def collect_feedback(count: int) -> list[Feedback]:
    """Collect a specified number of feedback records interactively."""
    if count < 1:
        raise ValueError("The number of records must be at least 1.")

    records: list[Feedback] = []
    for index in range(1, count + 1):
        print(f"\nCustomer {index} of {count}")
        name = input("Customer name: ").strip()
        while not name:
            print("Name cannot be empty.")
            name = input("Customer name: ").strip()

        while True:
            raw_rating = input("Rating (1–5): ").strip()
            try:
                rating = int(raw_rating)
                if 1 <= rating <= 5:
                    break
            except ValueError:
                pass
            print("Enter a whole number from 1 to 5.")

        comment = input("Feedback: ").strip()
        records.append(
            Feedback(name, rating, comment, categorize_rating(rating))
        )
    return records


def save_feedback(records: Iterable[Feedback], output_path: Path) -> None:
    """Write feedback records to CSV, creating parent directories if needed."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["name", "rating", "comment", "category"]
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        for record in records:
            writer.writerow(asdict(record))


def build_report(records: list[Feedback], keyword: str = "service") -> dict:
    """Return aggregate rating metrics and keyword frequency."""
    if not records:
        raise ValueError("At least one feedback record is required.")

    comments = " ".join(record.comment for record in records)
    words = re.findall(r"\b[\w'-]+\b", comments.casefold())
    return {
        "total_responses": len(records),
        "average_rating": mean(record.rating for record in records),
        "positive": sum(r.category == "Positive" for r in records),
        "neutral": sum(r.category == "Neutral" for r in records),
        "negative": sum(r.category == "Negative" for r in records),
        "keyword": keyword,
        "keyword_count": words.count(keyword.casefold()),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Collect customer feedback and export a CSV report."
    )
    parser.add_argument(
        "--count", type=int, default=5,
        help="number of customer records to collect (default: 5)",
    )
    parser.add_argument(
        "--output", type=Path, default=Path("data/customer_feedback.csv"),
        help="CSV output path (default: data/customer_feedback.csv)",
    )
    parser.add_argument(
        "--keyword", default="service",
        help="word to count in feedback comments (default: service)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.count < 1:
        raise SystemExit("--count must be at least 1.")

    records = collect_feedback(args.count)
    save_feedback(records, args.output)
    report = build_report(records, args.keyword)

    print("\nFeedback summary")
    print("----------------")
    print(f"Responses: {report['total_responses']}")
    print(f"Average rating: {report['average_rating']:.2f}/5")
    print(
        "Sentiment: "
        f"{report['positive']} positive, "
        f"{report['neutral']} neutral, "
        f"{report['negative']} negative"
    )
    print(
        f"Occurrences of '{report['keyword']}': "
        f"{report['keyword_count']}"
    )
    print(f"CSV saved to: {args.output}")


if __name__ == "__main__":
    main()
