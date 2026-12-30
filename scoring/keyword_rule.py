"""Per-turn correctness rule used in the paper (keyword rule, no LLM judge).
The comment in metrics.py about an LLM judge describes the course plan; no judge was used.

Uses metrics.py and common.py from this folder (copied unchanged from the course harness).
Run from the repository root:  python -c "from scoring.keyword_rule import correct"
"""
from .metrics import keywords_hit
from .common import same_citation


def correct(pred_ans: dict, gold: dict) -> int:
    """1 if the answer counts as correct for one scored turn, else 0.

    pred_ans: {"answer": str, "citations": [ids], "abstain": bool}
    gold:     {"answer_keywords": [...], "citations": [...], "abstain": bool, "exact_version": bool}
    """
    exact = bool(gold.get("exact_version"))
    gold_cites = gold.get("citations") or []
    abstained = bool(pred_ans.get("abstain"))
    if gold.get("abstain"):          # abstain-expected turn: correct iff the model abstained
        return int(abstained)
    if abstained:                    # answerable turn but the model abstained
        return 0
    if gold.get("answer_keywords"):  # every keyword (or one of its "|" alternatives) must appear
        return int(keywords_hit(pred_ans.get("answer") or "", gold["answer_keywords"]))
    # no keywords: citation match decides
    return int(bool(gold_cites) and all(
        any(same_citation(p, g, exact) for p in (pred_ans.get("citations") or [])) for g in gold_cites))
