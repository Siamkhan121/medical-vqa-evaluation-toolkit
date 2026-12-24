# Medical VQA Evaluation Toolkit

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE) ![Status: work in progress](https://img.shields.io/badge/status-work%20in%20progress-orange.svg) [![Last commit](https://img.shields.io/github/last-commit/Siamkhan121/medical-vqa-evaluation-toolkit)](https://github.com/Siamkhan121/medical-vqa-evaluation-toolkit/commits/main)

Tools and notes for evaluating Vision-Language Models on Medical Visual Question Answering, with a focus on language bias and reliability.

> **Status:** Work in progress. This is a research toolkit under development. It does not report benchmark results yet, and nothing here should be read as a clinical claim.

## Overview

Medical Visual Question Answering (Medical VQA) asks a model to answer a clinical question about a medical image. A high accuracy score alone does not show that the model actually used the image: it may be relying on language priors, answer distributions, or other shortcuts.

This repository collects small, transparent evaluation checks that help separate genuine visual grounding from language bias, so model behaviour can be inspected before any result is trusted.

## Why this matters

In healthcare settings, a model that answers correctly for the wrong reason is a reliability risk. If a Vision-Language Model gives the same answer with a blank image, a swapped image, or no image at all, its answers are not grounded in the patient image in front of it. Evaluation therefore needs counterfactual and consistency checks, not only headline accuracy.

## Research questions

- Does the model use the image, or can it answer from the question alone?
- How much does performance change when the image is blank, removed, or replaced with a different image?
- Are answers consistent under simple, meaning-preserving changes such as left/right rephrasing?
- Do reliability patterns differ across datasets, question types, and answer types (for example yes/no versus open-ended)?
- Which checks best predict failure on a new dataset or imaging modality?

## Datasets

Planned evaluation datasets (subject to each dataset's licence and access terms; no dataset files are redistributed here):

- **VQA-RAD** — radiology images with clinician questions.
- **SLAKE** — semantic labels and knowledge-enhanced Medical VQA.
- **PathVQA** — pathology images and questions.
- **Kvasir-VQA** — gastrointestinal endoscopy images and questions.

## Models

- **Qwen2.5-VL** — initial model family for evaluation experiments.

Additional open Vision-Language Models may be added for comparison as the toolkit matures.

## Planned evaluation checks

- **Accuracy** — exact-match accuracy against reference answers.
- **Balanced accuracy** — mean per-class recall, so majority answers cannot hide minority-class failure.
- **Blank image test** — replace the image with a blank image and measure how often the answer stays the same.
- **Counterfactual image test** — pair the question with a different image and check whether the answer changes appropriately.
- **Question-only baseline** — run the model with no image; a small gap versus the full model suggests language bias.
- **Left/right consistency** — check whether laterality answers flip correctly when the image is mirrored (for example, "left lung" should become "right lung").

Initial implementations of accuracy, balanced accuracy, question-only comparison, blank-image consistency, and left/right consistency live in `src/evaluation_checks.py`, with unit tests in `tests/test_evaluation_checks.py`. The full, question-only, blank-image, and counterfactual conditions, and how to interpret them together, are described in `docs/evaluation_protocol.md`.

## Repository structure

```text
medical-vqa-evaluation-toolkit/
├── README.md
├── LICENSE
├── requirements.txt
├── docs/
│   └── evaluation_protocol.md   # blank / counterfactual / question-only protocol
├── examples/
│   └── sample_predictions.csv   # synthetic example rows only (see below)
├── src/
│   └── evaluation_checks.py     # evaluation check implementations and demo
└── tests/
    └── test_evaluation_checks.py
```

## Examples

`examples/sample_predictions.csv` shows the intended shape for recording predictions: one row per question per condition, with `question_id`, `question`, `reference_answer`, `condition` (`full`, `question_only`, or `blank_image`), `prediction`, and `data_source` columns.

> **Synthetic data only.** Every row is labelled `data_source=synthetic_example_only`. The questions, reference answers, and predictions are invented to illustrate the format. They are not real patient data, not model outputs, and not experimental results, and no metric computed from this file should be reported as a finding.

## Getting started

```bash
pip install -r requirements.txt
python src/evaluation_checks.py
```

Running the module directly prints a small demo on synthetic sample data. The sample numbers illustrate the output format only; they are not experimental results. The current evaluation checks use only the Python standard library.

Run the unit tests:

```bash
python -m unittest discover -s tests -v
```

Then read `docs/evaluation_protocol.md` for the evaluation conditions and interpretation cautions, and inspect `examples/sample_predictions.csv` for the synthetic prediction format.

## Roadmap

- [x] Initial evaluation checks (accuracy, balanced accuracy, question-only, blank image)
- [x] Left/right consistency check
- [x] Tests for the evaluation checks
- [x] Evaluation protocol document (blank, counterfactual, and question-only conditions)
- [x] Synthetic sample predictions example
- [ ] Dataset loaders with documented splits and answer normalisation
- [ ] Qwen2.5-VL inference wrapper (full image, blank image, and question-only modes)
- [ ] Counterfactual image pairing checks beyond left/right mirroring
- [ ] Per-question-type and per-answer-type breakdowns
- [ ] Result tables and plots generated from saved predictions

## Connect

MD Siam Shahariar Khan — M.Sc. researcher at Dalian University of Technology, working on Medical AI and Vision-Language Models.

LinkedIn: https://www.linkedin.com/in/md-siam-shahariar-khan-18304321a

I am interested in connecting with researchers working on Medical AI, multimodal learning, and trustworthy AI for healthcare.

## Related repositories

- [multimodal-ai-notes](https://github.com/Siamkhan121/multimodal-ai-notes) — alignment, fusion, retrieval, and evaluation notes.
- [llm-evaluation-notes](https://github.com/Siamkhan121/llm-evaluation-notes) — benchmarks, rubrics, contamination, and judge bias.
- [computer-vision-basics](https://github.com/Siamkhan121/computer-vision-basics) — classification, detection, and evaluation metrics.
