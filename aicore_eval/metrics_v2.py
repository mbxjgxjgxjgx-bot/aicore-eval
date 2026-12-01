import re

from .metrics import normalize, score_output


def contains_answer(expected: str, actual: str) -> float:
    """1.0 if the expected answer appears as a whole word/phrase in the output."""
    exp = normalize(expected).strip(" .")
    act = normalize(actual)
    if not exp:
        return 0.0
    pattern = r"(?<!\w)" + re.escape(exp) + r"(?!\w)"
    return 1.0 if re.search(pattern, act) else 0.0


def score_output_v2(expected: str, actual: str, strict: bool = False) -> dict:
    """Improved scoring.

    strict=True  -> exact match only (for instruction-following tests).
    strict=False -> full credit if the answer appears as a whole word/phrase.
    """
    base = score_output(expected, actual)
    contains = contains_answer(expected, actual)
    if strict:
        combined = base["exact_match"]
    else:
        combined = max(base["combined_score"], contains)
    return {
        "exact_match": base["exact_match"],
        "keyword_match": base["keyword_match"],
        "contains_answer": contains,
        "combined_score": round(combined, 4),
    }