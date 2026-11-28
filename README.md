# Customer Feedback Management System

A Python command-line application developed as a Rita Africa Bootcamp project. It collects customer ratings and comments, classifies feedback by rating, exports records to CSV, and produces a simple summary.

> **Project type:** Python fundamentals / data collection and reporting  
> **Implementation:** Python 3.10+  
> **Dependencies:** Python standard library only  
> **Status:** Refactored and documented

## 1. Problem statement

Collecting customer feedback in a consistent format makes it easier to review satisfaction levels and identify recurring themes. This project provides an interactive workflow for recording customer names, 1–5 ratings and written comments, then exporting the records for review.

## 2. Objectives

- Collect a configurable number of customer feedback records.
- Validate ratings to ensure they fall within the 1–5 range.
- Categorise each response as Positive, Neutral or Negative.
- Save records to a structured CSV file.
- Calculate the average rating and sentiment totals.
- Count occurrences of a configurable keyword in feedback comments.

## 3. Repository structure

```text
RITA-AFRICA-PROJECT/
├── src/
│   └── customer_feedback.py
├── tests/
│   └── test_customer_feedback.py
├── PROJECT.py                 # Backward-compatible launcher
├── .gitignore
└── README.md
```

Generated CSV files are written under `data/` by default. That directory is excluded from version control because customer feedback can contain personal information.

## 4. Requirements

- Python 3.10 or later
- No third-party packages required

Check the installed Python version:

```bash
python --version
```

## 5. Run the application

From the repository root:

```bash
python PROJECT.py
```

Or run the implementation directly:

```bash
python src/customer_feedback.py
```

By default, the application collects five records and writes them to `data/customer_feedback.csv`.

### Optional arguments

Collect ten records and choose a different output path:

```bash
python PROJECT.py --count 10 --output data/branch-feedback.csv
```

Count a different keyword in the comments:

```bash
python PROJECT.py --count 8 --keyword delivery
```

## 6. Rating classification

| Rating | Category |
|---:|---|
| 4–5 | Positive |
| 3 | Neutral |
| 1–2 | Negative |

Invalid ratings are rejected and the user is prompted again.

## 7. Output

The CSV contains:

| Column | Description |
|---|---|
| `name` | Customer-provided name |
| `rating` | Integer rating from 1 to 5 |
| `comment` | Written feedback |
| `category` | Derived sentiment category |

The console summary reports response count, average rating, sentiment totals and keyword frequency.

## 8. Tests

Run automated unit tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

Tests cover rating classification, invalid rating handling, summary calculations, empty input handling and CSV export.

## 9. Design decisions and limitations

- Uses Python's built-in `csv`, `argparse`, `dataclasses`, `statistics` and `pathlib` modules. Pandas is not required for this small workflow.
- Feedback is collected interactively; there is no web interface, database, authentication or multi-user workflow.
- Sentiment is inferred from numeric ratings. The application does not perform natural-language sentiment analysis.
- Keyword counting is an exact-word count, not semantic analysis.
- CSV output is local. Apply appropriate access controls if it contains real customer information.

## 10. Potential enhancements

- Add persistent storage using SQLite or PostgreSQL.
- Add a web interface and role-based access controls.
- Add date/time, product and service-area fields.
- Add charts and trend reporting.
- Add privacy notices, retention rules and deletion workflows for customer data.
- Add structured logging and stronger operational error handling.

## 11. Project background

This repository preserves the original Rita Africa Bootcamp customer-feedback project while reorganising the code into a maintainable source-and-tests layout. Student-identifying details have been removed from the published source.

## 12. References

- [Python documentation](https://docs.python.org/3/)
- [Python csv module](https://docs.python.org/3/library/csv.html)
- [Python argparse module](https://docs.python.org/3/library/argparse.html)
- [Python unittest framework](https://docs.python.org/3/library/unittest.html)
