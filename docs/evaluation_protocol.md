# Evaluation protocol

> Status: work in progress. This document describes a planned protocol and
> how to interpret its checks. It reports no experimental results. Any
> numbers in this repository so far come from synthetic examples.

## Goal

Standard accuracy alone cannot show whether a Vision-Language Model (VLM)
uses the medical image, or whether it answers from language priors and
answer-frequency bias. This protocol therefore evaluates the same questions
under several conditions and compares the answers.

## Conditions

For every question, record predictions under each condition using identical
decoding settings (prompt wording, temperature, and answer format) unless
the condition itself is the variable being changed.

| Condition | Image input | Question input | Purpose |
| --- | --- | --- | --- |
| Full | Original image | Original question | Normal task performance |
| Question-only | No image | Original question | How far language priors alone get |
| Blank image | Blank / uniform image | Original question | Whether removing visual evidence changes answers |
| Counterfactual | Edited or swapped image | Original question | Whether answers track the changed visual evidence |

### Question-only baseline

Run the model with the question and no image. If question-only accuracy is
close to full accuracy, the benchmark questions may be answerable from
language priors, or the model may be ignoring the image.

Report:

- full accuracy;
- question-only accuracy;
- image gain = full accuracy - question-only accuracy.

An image gain near zero is a warning sign, not proof of a single cause: it
can reflect dataset bias, model behaviour, or both. `compare_question_only`
in `src/evaluation_checks.py` computes these quantities.

### Blank-image check

Replace the image with a blank (uniform) image of the same size, keeping the
question unchanged. A model using visual evidence should usually change its
answer, become uncertain, or perform worse; identical confident answers
suggest the image is not influencing the output.

Report:

- unchanged rate: share of answers identical to the full condition;
- blank-image accuracy.

A high unchanged rate together with high blank-image accuracy is a warning
sign. `blank_image_consistency` in `src/evaluation_checks.py` computes
these quantities.

### Counterfactual checks

Change one clinically meaningful aspect of the image while keeping the
question fixed, and check whether the answer changes in the expected
direction. Planned examples include:

- left/right: mirror the image or swap the side referred to, so a correct
  "left" answer should become "right" (and vice versa);
- presence/absence: use a matched image with and without the finding;
- swapped image: pair the question with a different patient's image of the
  same modality and check that answers do not simply repeat.

Counterfactual pairs must be clinically valid: mirroring, for example, is
only meaningful when laterality markers and anatomy make the mirrored image
interpretable. Invalid counterfactuals measure the edit, not the model.

## Metrics to report together

- Accuracy (exact match after simple normalisation).
- Balanced accuracy (mean per-class recall), so majority answers such as
  "yes" cannot hide failure on minority classes.
- Answer distribution per condition, to spot answer collapse.
- Image gain (full minus question-only).
- Blank-image unchanged rate and blank-image accuracy.
- Counterfactual consistency: share of pairs whose answer changed in the
  expected direction.
- Results split by question type (yes/no, laterality, modality, finding).

## Recording predictions

Keep one row per question per condition, with at least: question id,
question, reference answer, condition, and model prediction. The synthetic
file in `examples/sample_predictions.csv` shows the intended shape; it is
illustrative only and contains no real patient data or model outputs.

## Interpretation cautions

- These checks are diagnostics, not clinical validation.
- Exact-match scoring penalises clinically equivalent phrasing; report the
  normalisation used.
- Small samples make per-class and per-question-type numbers unstable;
  report counts alongside rates.
- Never present synthetic or demo numbers as experimental results.
