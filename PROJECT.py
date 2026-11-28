"""Compatibility launcher for the refactored customer feedback application."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from customer_feedback import main  # noqa: E402


if __name__ == "__main__":
    main()
