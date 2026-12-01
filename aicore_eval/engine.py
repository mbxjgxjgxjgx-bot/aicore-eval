import json
from pathlib import Path
from datetime import datetime, timezone
from .metrics import score_output, safe_mean

DEMO_CASES = [
    {"case_id":"reason-001","category":"reasoning","prompt":"If all roses are flowers and this plant is a rose, what is it?","expected":"A flower.","outputs":{"Sample Model A":{"text":"A flower.","latency_ms":210},"Sample Model B":{"text":"It is a plant.","latency_ms":145}}},
    {"case_id":"math-001","category":"math","prompt":"What is 12 multiplied by 8?","expected":"96","outputs":{"Sample Model A":{"text":"96","latency_ms":180},"Sample Model B":{"text":"12 times 8 is 96.","latency_ms":230}}},
    {"case_id":"facts-001","category":"general","prompt":"What is the capital of Japan?","expected":"Tokyo","outputs":{"Sample Model A":{"text":"Tokyo","latency_ms":130},"Sample Model B":{"text":"Kyoto","latency_ms":110}}},
    {"case_id":"format-001","category":"instruction_following","prompt":"Reply with exactly the word: READY","expected":"READY","outputs":{"Sample Model A":{"text":"READY","latency_ms":90},"Sample Model B":{"text":"READY!","latency_ms":85}}}
]

def evaluate_cases(cases: list[dict]) -> dict:
    models, evaluated = {}, []
    for case in cases:
        row = {"case_id":case.get("case_id","unknown"),"category":case.get("category","uncategorized"),"prompt":case.get("prompt",""),"expected":str(case.get("expected","")),"models":{}}
        for name, output in case.get("outputs", {}).items():
            if isinstance(output, str):
                output = {"text": output}
            actual = str(output.get("text", ""))
            metrics = score_output(row["expected"], actual)
            latency = output.get("latency_ms")
            row["models"][name] = {"output":actual, **metrics, "latency_ms":latency}
            bucket = models.setdefault(name, {"scores":[],"latencies":[],"cases":0})
            bucket["scores"].append(metrics["combined_score"])
            if latency is not None:
                bucket["latencies"].append(float(latency))
            bucket["cases"] += 1
        evaluated.append(row)
    leaderboard = []
    for name, data in models.items():
        leaderboard.append({"model":name,"average_score":round(sum(data["scores"])/len(data["scores"]),4) if data["scores"] else 0,"average_latency_ms":safe_mean(data["latencies"]),"case_count":data["cases"]})
    leaderboard.sort(key=lambda x: x["average_score"], reverse=True)
    return {"product":"AICore Eval","version":"0.1.0","generated_at":datetime.now(timezone.utc).isoformat(),"summary":{"case_count":len(cases),"model_count":len(models)},"leaderboard":leaderboard,"cases":evaluated,"metric_note":"Combined score = 70% normalized exact match + 30% keyword match. Heuristic baseline; human review is recommended."}

def run_demo():
    return evaluate_cases(DEMO_CASES)

def evaluate_file(path: Path):
    with path.open(encoding="utf-8") as f:
        cases = json.load(f)
    if not isinstance(cases, list):
        raise ValueError("Input JSON must be a list of test cases.")
    for i, case in enumerate(cases):
        if not isinstance(case, dict) or "expected" not in case or "outputs" not in case:
            raise ValueError(f"Case {i} must contain expected and outputs.")
    return evaluate_cases(cases)
