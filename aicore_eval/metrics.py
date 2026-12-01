import re
import statistics

def normalize(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"\s+", " ", value)
    return re.sub(r"[^\w\s.+-]", "", value)

def keyword_score(expected: str, actual: str) -> float:
    tokens = [t for t in normalize(expected).split() if len(t) > 1]
    if not tokens:
        return float(normalize(expected) == normalize(actual))
    actual_tokens = set(normalize(actual).split())
    return sum(token in actual_tokens for token in tokens) / len(tokens)

def score_output(expected: str, actual: str) -> dict:
    exact = float(normalize(expected) == normalize(actual))
    keyword = keyword_score(expected, actual)
    return {
        "exact_match": round(exact, 4),
        "keyword_match": round(keyword, 4),
        "combined_score": round(0.7 * exact + 0.3 * keyword, 4),
    }

def safe_mean(values: list[float]):
    return round(statistics.mean(values), 2) if values else None
