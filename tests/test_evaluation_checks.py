"""Unit tests for src/evaluation_checks.py.

Run from the repository root with either:
    python -m unittest discover -s tests -v
    python -m pytest tests -q

All examples below are synthetic and are not experimental results.
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from evaluation_checks import (  # noqa: E402
    accuracy,
    answer_distribution,
    balanced_accuracy,
    blank_image_consistency,
    compare_question_only,
)


class TestAccuracy(unittest.TestCase):
    def test_accuracy_normalises_case_and_whitespace(self):
        references = ["Yes", "no", "Left lung"]
        predictions = [" yes ", "No", "right lung"]
        self.assertAlmostEqual(accuracy(references, predictions), 2 / 3)

    def test_accuracy_rejects_mismatched_lengths(self):
        with self.assertRaises(ValueError):
            accuracy(["yes"], ["yes", "no"])

    def test_accuracy_rejects_empty_input(self):
        with self.assertRaises(ValueError):
            accuracy([], [])


class TestBalancedAccuracy(unittest.TestCase):
    def test_majority_answer_cannot_hide_minority_failure(self):
        # Plain accuracy is 0.75, but the "no" class is never recovered.
        references = ["yes", "yes", "yes", "no"]
        predictions = ["yes", "yes", "yes", "yes"]
        self.assertAlmostEqual(accuracy(references, predictions), 0.75)
        self.assertAlmostEqual(balanced_accuracy(references, predictions), 0.5)

    def test_balanced_accuracy_perfect_predictions(self):
        references = ["yes", "no", "left", "right"]
        self.assertAlmostEqual(balanced_accuracy(references, references), 1.0)


class TestQuestionOnly(unittest.TestCase):
    def test_image_gain_is_full_minus_question_only(self):
        references = ["yes", "no", "yes", "no"]
        full = ["yes", "no", "yes", "no"]
        question_only = ["yes", "yes", "yes", "yes"]
        result = compare_question_only(references, full, question_only)
        self.assertAlmostEqual(result.full_accuracy, 1.0)
        self.assertAlmostEqual(result.question_only_accuracy, 0.5)
        self.assertAlmostEqual(result.image_gain, 0.5)

    def test_zero_image_gain_is_visible_in_summary(self):
        references = ["yes", "no"]
        result = compare_question_only(references, references, references)
        self.assertAlmostEqual(result.image_gain, 0.0)
        self.assertIn("image gain=+0.000", result.summary())


class TestBlankImage(unittest.TestCase):
    def test_unchanged_rate_and_blank_accuracy(self):
        references = ["yes", "no", "left"]
        full = ["yes", "no", "left"]
        blank = ["yes", "yes", "left"]
        result = blank_image_consistency(references, full, blank)
        self.assertEqual(result.total, 3)
        self.assertEqual(result.unchanged, 2)
        self.assertAlmostEqual(result.unchanged_rate, 2 / 3)
        self.assertAlmostEqual(result.blank_accuracy, 2 / 3)

    def test_all_answers_unchanged_with_blank_image(self):
        references = ["yes", "no"]
        result = blank_image_consistency(references, references, references)
        self.assertAlmostEqual(result.unchanged_rate, 1.0)


class TestAnswerDistribution(unittest.TestCase):
    def test_counts_are_normalised(self):
        counts = answer_distribution(["Yes", " yes ", "No"])
        self.assertEqual(counts["yes"], 2)
        self.assertEqual(counts["no"], 1)


if __name__ == "__main__":
    unittest.main()
