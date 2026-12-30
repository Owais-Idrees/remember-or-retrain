# Remember or Retrain?

Scores, scoring code and a data card for the paper **"Remember or Retrain? Memory vs. Fine-Tuning in Small Legal Assistants for Pakistan"**.

## Study in brief

The data come from QanoonArena, the third assignment of the AI-4016 Agentic AI course at FAST-NUCES Islamabad. Student teams built a small legal assistant for Pakistani law. Each team chose one memory design (M1 summary, M2 fact table, M3 dated graph) and one training design (A1 QLoRA fine-tuning, A2 fine-tuning plus DPO). Each team's system was compared with a baseline that has neither (M0+A0) on a secret test set of 371 sessions with 372 scored turns, using seeds 13, 42 and 2026.

## Contents

| Path | What it holds |
|---|---|
| `data/runs_secret_test.csv` | One row per team, configuration and seed: score, accuracy, citation F1, abstain F1, memory recall, efficiency, tokens per turn, ungrounded rate. |
| `data/contrasts_*.csv`, `data/mixed_effects_contrasts.csv`, `data/sensitivity_lenient_accuracy.csv` | Effect estimates reported in the paper (memory, training, and both together, against the baseline). |
| `data/team_error_labels.csv`, `data/error_class*.csv`, `data/team_label_shares.csv` | Error classes assigned to wrong answers, and their shares by version. |
| `data/human_check_labels.csv` | The 100 answers of the human check: version, question type, keyword-rule verdict and human label (no question or answer text). |
| `scoring/metrics.py`, `scoring/common.py` | The course harness scoring code, unchanged. |
| `scoring/keyword_rule.py` | The per-turn correctness rule used for the paper (keyword match, no LLM judge). |
| `DATA_CARD.md` | Column definitions, what was released and what was withheld. |

## What is not released

The secret test questions and answer key, the students' model outputs, and any student-written text are not in this repository. Team names are replaced by random labels (T01, T02, and so on).

## Citation

Please cite the paper once it is published. A Zenodo DOI for this repository will be added here.

## Licence

Code: MIT (see `LICENSE`). Data tables: CC BY 4.0.
