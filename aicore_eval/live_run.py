import copy
import json
from pathlib import Path

from .engine import evaluate_cases
from .metrics_v2 import score_output_v2
from .ollama_client import ask_model

SUITE_PATH = Path("C:/Users/HP/Desktop/aicore_eval/tests_suite.json")
STRICT_CATEGORIES = {"instruction_following"}


def load_cases() -> list:
    """Read test cases from tests_suite.json."""
    with SUITE_PATH.open(encoding="utf-8") as f:
        cases = json.load(f)
    return copy.deepcopy(cases)


def run_live(model_names: list) -> dict:
    """Run the test cases on real Ollama models with improved scoring."""
    cases = load_cases()
    for case in cases:
        outputs = {}
        for name in model_names:
            print(f"Testing {name} on {case.get('case_id')} ...")
            outputs[name] = ask_model(name, case.get("prompt", ""))
        case["outputs"] = outputs
    report = evaluate_cases(cases)

    # Re-score with the improved metric and rebuild the leaderboard.
    totals = {}
    for row in report["cases"]:
        strict = row.get("category") in STRICT_CATEGORIES
        for name, data in row["models"].items():
            new = score_output_v2(row["expected"], data["output"], strict=strict)
            data.update(new)
            totals.setdefault(name, []).append(new["combined_score"])

    for entry in report["leaderboard"]:
        scores = totals.get(entry["model"], [])
        if scores:
            entry["average_score"] = round(sum(scores) / len(scores), 4)
    report["leaderboard"].sort(key=lambda x: x["average_score"], reverse=True)
    report["metric_note"] = (
        "Score = whole-answer match (full credit if the expected answer appears "
        "as a whole word/phrase); instruction-following tests require exact match."
    )
    return report