"""Answer normalization helpers for medical VQA evaluation.

Normalization must be documented and applied identically to model
outputs and reference answers, otherwise exact-match scores are not
comparable across runs.
"""

import re
import string

_ARTICLES = {"a", "an", "the"}
_PUNCTUATION = str.maketrans("", "", string.punctuation)


def normalize_answer(text):
    """Return a canonical form of a short answer string.

    Steps: lowercase, remove punctuation, drop articles, and collapse
    repeated whitespace. Numbers and negations are kept, because they
    often change the clinical meaning of an answer.
    """
    if text is None:
        return ""
    lowered = str(text).lower().translate(_PUNCTUATION)
    tokens = [t for t in lowered.split() if t not in _ARTICLES]
    return " ".join(tokens)


def exact_match(prediction, reference):
    """True when prediction and reference match after normalization."""
    return normalize_answer(prediction) == normalize_answer(reference)


def token_f1(prediction, reference):
    """Token-level F1 between prediction and reference.

    Useful as a softer companion to exact match for answers that
    contain extra descriptive words.
    """
    pred_tokens = normalize_answer(prediction).split()
    ref_tokens = normalize_answer(reference).split()
    if not pred_tokens or not ref_tokens:
        return 1.0 if pred_tokens == ref_tokens else 0.0
    common = 0
    remaining = list(ref_tokens)
    for token in pred_tokens:
        if token in remaining:
            remaining.remove(token)
            common += 1
    if common == 0:
        return 0.0
    precision = common / len(pred_tokens)
    recall = common / len(ref_tokens)
    return 2 * precision * recall / (precision + recall)


_WHITESPACE = re.compile(r"\s+")


def collapse_whitespace(text):
    """Collapse runs of whitespace into single spaces."""
    return _WHITESPACE.sub(" ", str(text)).strip()
