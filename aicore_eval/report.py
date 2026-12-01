import json
from pathlib import Path
from html import escape

def render_html(results: dict) -> str:
    rows = []
    for item in results["leaderboard"]:
        latency = item["average_latency_ms"]
        latency_text = f"{latency} ms" if latency is not None else "Not supplied"
        rows.append("<tr><td>{}</td><td>{:.1%}</td><td>{}</td><td>{}</td></tr>".format(
            escape(item["model"]), item["average_score"], latency_text, item["case_count"]))
    details = []
    for case in results["cases"]:
        model_rows = []
        for name, data in case["models"].items():
            latency = f'{data["latency_ms"]} ms' if data["latency_ms"] is not None else "—"
            model_rows.append("<tr><td>{}</td><td>{}</td><td>{:.1%}</td><td>{}</td></tr>".format(
                escape(name), escape(data["output"]), data["combined_score"], latency))
        details.append("""
<section class="case"><h3>{} <small>{}</small></h3>
<p><b>Prompt:</b> {}</p><p><b>Expected:</b> {}</p>
<table><thead><tr><th>Model</th><th>Output</th><th>Score</th><th>Latency</th></tr></thead>
<tbody>{}</tbody></table></section>""".format(
            escape(case["case_id"]), escape(case["category"]), escape(case["prompt"]),
            escape(case["expected"]), "".join(model_rows)))
    return """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>AICore Eval Report</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#101522;color:#edf2fa;font:15px/1.6 system-ui,Arial}}
main{{max-width:1050px;margin:36px auto;padding:0 20px}}h1{{font-size:30px}}
.muted,small,.note{{color:#a9b5c8}}.panel,.case{{background:#192235;border:1px solid #34415a;border-radius:14px;padding:18px;margin:16px 0;overflow:auto}}
table{{width:100%;border-collapse:collapse;text-align:left}}th,td{{padding:10px;border-bottom:1px solid #34415a;vertical-align:top}}
th{{color:#a9b5c8}}.metric{{display:inline-block;margin:8px 18px 0 0}}.metric strong{{display:block;font-size:25px;color:#78a9ff}}
.note{{font-size:13px}}
</style></head><body><main>
<h1>AICore Eval</h1><div class="muted">Live model evaluation report (Ollama) · {}</div>
<div class="panel"><div class="metric"><strong>{}</strong>Test cases</div>
<div class="metric"><strong>{}</strong>Models</div></div>
<h2>Leaderboard</h2><div class="panel"><table><thead><tr><th>Model</th><th>Average score</th><th>Average latency</th><th>Cases</th></tr></thead><tbody>{}</tbody></table></div>
<h2>Case details</h2>{}
<p class="note">{}</p><p class="note">Early prototype. Scores are heuristic and require validation with human review.</p>
</main></body></html>""".format(escape(results["generated_at"]), results["summary"]["case_count"],
    results["summary"]["model_count"], "".join(rows), "".join(details), escape(results["metric_note"]))

def write_reports(results: dict, output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    jp, hp = output_dir/"latest_report.json", output_dir/"latest_report.html"
    jp.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    hp.write_text(render_html(results), encoding="utf-8")
    return {"json":str(jp), "html":str(hp)}
