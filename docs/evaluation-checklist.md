# Medical VQA Evaluation Checklist

A practical checklist for evaluating vision-language models on medical
visual question answering. It is a process aid, not a substitute for
clinical validation.

## Before running a model

- [ ] Record the dataset name, version, license, and split used.
- [ ] Check for patient-level leakage between train and test splits.
- [ ] Freeze prompts, decoding settings, and answer-normalization rules.
- [ ] Define how unanswered, ambiguous, or malformed outputs are scored.
- [ ] Note image preprocessing: resizing, cropping, and contrast changes.

## Metrics

- [ ] Report exact-match accuracy only after documented normalization.
- [ ] Break results down by question type (e.g. yes/no, counting, location).
- [ ] Break results down by modality and anatomical region where labels exist.
- [ ] Report sample size next to every percentage.
- [ ] Include a majority-class or language-only baseline to expose shortcuts.

## Bias and robustness checks

- [ ] Shuffle or remove the image and confirm performance actually drops.
- [ ] Test paraphrased questions for the same image.
- [ ] Check whether answer frequency alone predicts the model's output.
- [ ] Inspect failures for hallucinated findings not visible in the image.

## Reporting

- [ ] Publish prompts, seeds, model version, and evaluation code.
- [ ] Show representative failures, not only aggregate scores.
- [ ] State limitations: dataset size, label noise, and population coverage.
- [ ] Never present benchmark scores as evidence of clinical safety.
