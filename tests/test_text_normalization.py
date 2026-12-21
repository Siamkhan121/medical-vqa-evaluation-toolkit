"""Tests for src/text_normalization.py.

Run from the repository root with:
    python -m unittest discover -s tests
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from text_normalization import exact_match, normalize_answer, token_f1


class TestNormalizeAnswer(unittest.TestCase):
    def test_lowercases_and_strips_punctuation(self):
        self.assertEqual(normalize_answer("Pleural Effusion."), "pleural effusion")

    def test_drops_articles(self):
        self.assertEqual(normalize_answer("the left lung"), "left lung")

    def test_keeps_negation_and_numbers(self):
        self.assertEqual(normalize_answer("No 2 lesions"), "no 2 lesions")

    def test_none_becomes_empty(self):
        self.assertEqual(normalize_answer(None), "")


class TestExactMatch(unittest.TestCase):
    def test_match_after_normalization(self):
        self.assertTrue(exact_match("Yes.", "yes"))

    def test_negation_is_not_a_match(self):
        self.assertFalse(exact_match("no effusion", "effusion"))


class TestTokenF1(unittest.TestCase):
    def test_identical_answers_score_one(self):
        self.assertEqual(token_f1("left lung", "left lung"), 1.0)

    def test_no_overlap_scores_zero(self):
        self.assertEqual(token_f1("heart", "lung"), 0.0)

    def test_partial_overlap(self):
        score = token_f1("left pleural effusion", "pleural effusion")
        self.assertAlmostEqual(score, 0.8)

    def test_empty_answers(self):
        self.assertEqual(token_f1("", ""), 1.0)
        self.assertEqual(token_f1("", "yes"), 0.0)


if __name__ == "__main__":
    unittest.main()
