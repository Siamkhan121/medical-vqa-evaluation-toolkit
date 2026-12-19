"""Evaluation checks for Medical Visual Question Answering.

Small, transparent helpers for inspecting whether a Vision-Language Model
is actually using the image, or answering from language priors alone.

This module is part of a work-in-progress research toolkit. It contains no
experimental results; the demo at the bottom uses synthetic sample data.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Iterable, Sequence


def _normalise(answer: str) -> str:
    """Lower-case and trim an answer for exact-match comparison."""
    return " ".join(str(answer).strip().lower().split())


def _check_same_length(*sequences: Sequence[str]) -> int:
    lengths = {len(sequence) for sequence in sequences}
    if len(lengths) != 1:
        raise ValueError("All answer sequences must have the same length.")
    length = lengths.pop()
    if length == 0:
        raise ValueError("At least one answer is required.")
    return length


def accuracy(references: Sequence[str], predictions: Sequence[str]) -> float:
    """Exact-match accuracy after simple normalisation."""
    total = _check_same_length(references, predictions)
    correct = sum(
        _normalise(reference) == _normalise(prediction)
        for reference, prediction in zip(references, predictions)
    )
    return correct / total


def balanced_accuracy(
    references: Sequence[str], predictions: Sequence[str]
) -> float:
    """Mean per-class recall, so majority answers cannot hide failure."""
    _check_same_length(references, predictions)
    classes = sorted({_normalise(reference) for reference in references})
    recalls = []
    for label in classes:
        support = sum(_normalise(reference) == label for reference in references)
        correct = sum(
            _normalise(reference) == label
            and _normalise(prediction) == label
            for reference, prediction in zip(references, predictions)
        )
        recalls.append(correct / support)
    return sum(recalls) / len(recalls)


@dataclass(frozen=True)
class QuestionOnlyComparison:
    """Full-model versus question-only (no image) performance."""

    full_accuracy: float
    question_only_accuracy: float

    @property
    def image_gain(self) -> float:
        """Accuracy gained by showing the image. Near zero is a warning."""
        return self.full_accuracy - self.question_only_accuracy

    def summary(self) -> str:
        return (
            f"full accuracy={self.full_accuracy:.3f}, "
            f"question-only accuracy={self.question_only_accuracy:.3f}, "
            f"image gain={self.image_gain:+.3f}"
        )


def compare_question_only(
    references: Sequence[str],
    full_predictions: Sequence[str],
    question_only_predictions: Sequence[str],
) -> QuestionOnlyComparison:
    """Compare predictions with the image against a question-only baseline."""
    _check_same_length(references, full_predictions, question_only_predictions)
    return QuestionOnlyComparison(
        full_accuracy=accuracy(references, full_predictions),
        question_only_accuracy=accuracy(references, question_only_predictions),
    )


@dataclass(frozen=True)
class BlankImageSummary:
    """How answers change when the image is replaced with a blank image."""

    total: int
    unchanged: int
    blank_accuracy: float

    @property
    def unchanged_rate(self) -> float:
        """Share of answers identical with a blank image. High is a warning."""
        return self.unchanged / self.total

    def summary(self) -> str:
        return (
            f"unchanged with blank image: {self.unchanged}/{self.total} "
            f"({self.unchanged_rate:.1%}), "
            f"blank-image accuracy={self.blank_accuracy:.3f}"
        )


def blank_image_consistency(
    references: Sequence[str],
    full_predictions: Sequence[str],
    blank_predictions: Sequence[str],
) -> BlankImageSummary:
    """Summarise answer stability under a blank-image counterfactual."""
    total = _check_same_length(references, full_predictions, blank_predictions)
    unchanged = sum(
        _normalise(full) == _normalise(blank)
        for full, blank in zip(full_predictions, blank_predictions)
    )
    return BlankImageSummary(
        total=total,
        unchanged=unchanged,
        blank_accuracy=accuracy(references, blank_predictions),
    )


def answer_distribution(answers: Iterable[str]) -> Counter:
    """Count normalised answers, useful for spotting answer collapse."""
    return Counter(_normalise(answer) for answer in answers)


def _demo() -> None:
    """CLI demo on synthetic sample data (not experimental results)."""
    references = ["yes", "no", "yes", "left lung", "no", "right lung"]

    full = ["yes", "no", "no", "left lung", "no", "right lung"]
    question_only = ["yes", "yes", "yes", "left lung", "yes", "left lung"]
    blank = ["yes", "yes", "yes", "left lung", "yes", "left lung"]

    print("Medical VQA evaluation checks - synthetic demo")
    print(f"accuracy:          {accuracy(references, full):.3f}")
    print(f"balanced accuracy: {balanced_accuracy(references, full):.3f}")
    print("question-only:    ", compare_question_only(
        references, full, question_only).summary())
    print("blank image:      ", blank_image_consistency(
        references, full, blank).summary())
    print("answer distribution:", dict(answer_distribution(full)))


def left_right_consistency(
    original_predictions: Sequence[str],
    mirrored_predictions: Sequence[str],
) -> float:
    """Share of laterality answers that flip correctly under mirroring.

    A counterfactual check for left/right questions: when the image is
    mirrored, a prediction that used laterality should swap sides, so
    "left" should become "right" and "left lung" should become
    "right lung". Answers that repeat the original side, or change to
    something unrelated, count as inconsistent.

    Only pairs whose original prediction contains the token "left" or
    "right" are scored; other answers carry no laterality to flip.
    Comparison uses the same normalisation as the other checks in this
    module. Raises ValueError if the sequences differ in length, are
    empty, or contain no left/right answers to score.

    Note: mirroring is only a valid counterfactual when laterality
    markers and anatomy make the mirrored image clinically
    interpretable; see docs/evaluation_protocol.md.
    """
    _check_same_length(original_predictions, mirrored_predictions)
    swap = {"left": "right", "right": "left"}
    scored = 0
    consistent = 0
    for original, mirrored in zip(original_predictions, mirrored_predictions):
        tokens = _normalise(original).split()
        if not any(token in swap for token in tokens):
            continue
        scored += 1
        expected = " ".join(swap.get(token, token) for token in tokens)
        if _normalise(mirrored) == expected:
            consistent += 1
    if scored == 0:
        raise ValueError("No left/right answers to score.")
    return consistent / scored


if __name__ == "__main__":
    _demo()
