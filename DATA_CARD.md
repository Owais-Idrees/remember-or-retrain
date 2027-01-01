# Data card

## Origin

Scores come from running student-built legal assistants (38 teams submitted; 29 produced complete runs) (course AI-4016, Fall 2026, FAST-NUCES Islamabad) on a secret test set after submission. Students signed a consent form for the use of their coursework in research. No written institutional ethics approval was obtained.

## Test set

371 sessions, 931 turns, 372 scored turns. 100 sessions were written by the instructor (20 for each of five session types, T1 to T5) and 271 were written by students. Runs use seeds 13, 42 and 2026. The model behind every system is Qwen/Qwen3-4B-Instruct-2507, loaded in 4-bit.

## Scoring

Correctness is a keyword rule, not an LLM judge. A turn counts as correct when the answer contains every gold keyword (alternatives are separated by "|") and the model did not abstain. When abstaining was the expected behaviour, the turn counts as correct only if the model abstained. When a turn has no keywords, a citation match decides. See `scoring/keyword_rule.py`. The composite score combines accuracy, citation F1, abstain F1, memory recall and efficiency, as defined in the paper.

## Files

### runs_secret_test.csv

| Column | Meaning |
|---|---|
| team | Random team label (T01 and up) |
| type | The combination the team built, for example M3+A2 |
| cfg | The configuration evaluated in this run, for example M3+A0 |
| version | base, mem, train or both |
| seed | 13, 42 or 2026 |
| score | Composite score, 0 to 100 |
| accuracy, citation_f1, abstain_f1, memory_recall, efficiency | Component metrics |
| tokens_per_turn | Mean tokens per turn |
| ungrounded_rate | Share of citations not found in the retrieved material |
| n_turns | Turns that produced a usable answer in this run |

### human_check_second_labels.csv

400 labels on 150 scored questions. Columns: question (random label), team, version (mem or both), stype (session type), rater (A or B), overlap (1 if both raters labelled the item), rule_correct, human_correct. Each rater labelled 100 shared items and 100 items of their own.

### amendment_sensitivity.csv

Accuracy (%) under the released rule and under a stricter check that also requires the name or number of the amending law on 54 amendment questions. The matching patterns are not released because they would reveal answers to the secret test.

### full_history/

Runs of the two-turn window and the full-history baseline (`baseline_runs.csv`), their contrasts, a comparison with the memory designs, and paired accuracy by team and design (`fullhistory_paired_by_team.csv`; rows have new random labels that do not link to the team labels elsewhere).

### team_error_labels.csv

One row per wrong answer that was assigned an error class: team, config, seed, session_id, turn, code and secondary_code (error classes, defined in the paper), a short note, version and split (dev, secret or other). Notes describe the failure in the labeller's words and do not reproduce full answers.

### Other tables

Effect estimates and error-class shares used for the paper's tables and figures. Column names are self-explanatory.

## Withheld

Secret test questions and answer key, per-turn model outputs, student reports and code, and any student-written text.

## Known limits

A keyword rule can mark correct answers worded differently as wrong. The paper reports a lenient re-scoring (`data/sensitivity_lenient_accuracy.csv`), and a human check of 100 answers is described in the paper (`data/human_check_labels.csv`: one labeller, four items read twice, three of those labels changed; no question or answer text). A second check by two further labellers is in `data/human_check_second_labels.csv`.
