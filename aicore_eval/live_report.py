import json
from pathlib import Path

from .live_run import run_live
from .report import render_html

REPORTS_DIR = Path("C:/Users/HP/Desktop/aicore_eval/reports")

def make_live_report(model_names: list) -> dict:
    """Run models on real Ollama and write live_report.html / live_report.json."""
    results = run_live(model_names)
    REPORTS_DIR.mkdir(exist_ok=True)

    html_path = REPORTS_DIR / "live_report.html"
    json_path = REPORTS_DIR / "live_report.json"

    html_path.write_text(render_html(results), encoding="utf-8")
    json_path.write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print("HTML report:", html_path)
    print("JSON report:", json_path)
    return results