import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from customer_feedback import (  # noqa: E402
    Feedback,
    build_report,
    categorize_rating,
    save_feedback,
)


class CategorizationTests(unittest.TestCase):
    def test_rating_categories(self):
        self.assertEqual(categorize_rating(5), "Positive")
        self.assertEqual(categorize_rating(4), "Positive")
        self.assertEqual(categorize_rating(3), "Neutral")
        self.assertEqual(categorize_rating(2), "Negative")
        self.assertEqual(categorize_rating(1), "Negative")

    def test_rating_out_of_range_is_rejected(self):
        for rating in (0, 6):
            with self.subTest(rating=rating):
                with self.assertRaises(ValueError):
                    categorize_rating(rating)


class ReportingTests(unittest.TestCase):
    def setUp(self):
        self.records = [
            Feedback("Customer A", 5, "Excellent service!", "Positive"),
            Feedback("Customer B", 3, "Average support service", "Neutral"),
            Feedback("Customer C", 1, "Poor response", "Negative"),
        ]

    def test_report_metrics(self):
        report = build_report(self.records)
        self.assertEqual(report["total_responses"], 3)
        self.assertEqual(report["average_rating"], 3)
        self.assertEqual(report["positive"], 1)
        self.assertEqual(report["neutral"], 1)
        self.assertEqual(report["negative"], 1)
        self.assertEqual(report["keyword_count"], 2)

    def test_empty_report_is_rejected(self):
        with self.assertRaises(ValueError):
            build_report([])

    def test_csv_export(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "nested" / "feedback.csv"
            save_feedback(self.records, output)
            content = output.read_text(encoding="utf-8")
            self.assertIn("name,rating,comment,category", content)
            self.assertIn("Customer A,5,Excellent service!,Positive", content)


if __name__ == "__main__":
    unittest.main()
