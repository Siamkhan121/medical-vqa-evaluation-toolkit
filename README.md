# Medical VQA Evaluation Toolkit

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
- **Left/right consistency** — check agreement on paired questions that differ only in left/right wording.

Initial implementations of accuracy, balanced accuracy, question-only comparison, and blank-image consistency summaries live in `src/evaluation_checks.py`.

## Repository structure

```text
medical-vqa-evaluation-toolkit/
├── README.md
├── LICENSE
├── requirements.txt
└── src/
    └── evaluation_checks.py
```

## Getting started

```bash
pip install -r requirements.txt
python src/evaluation_checks.py
```

Running the module directly prints a small demo on synthetic sample data. The sample numbers illustrate the output format only; they are not experimental results.

## Roadmap

- [ ] Dataset loaders with documented splits and answer normalisation
- [ ] Qwen2.5-VL inference wrapper (full image, blank image, and question-only modes)
- [ ] Counterfactual image pairing and left/right consistency checks
- [ ] Per-question-type and per-answer-type breakdowns
- [ ] Result tables and plots generated from saved predictions
- [ ] Tests for the evaluation checks

## Connect

MD Siam Shahariar Khan — M.Sc. researcher at Dalian University of Technology, working on Medical AI and Vision-Language Models.

LinkedIn: https://www.linkedin.com/in/md-siam-shahariar-khan-18304321a

I am interested in connecting with researchers working on Medical AI, multimodal learning, and trustworthy AI for healthcare.
