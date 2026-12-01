# AICore Eval

Offline-first MVP for evaluating and comparing language-model outputs.

## Features
- Reproducible benchmark from JSON test cases
- Normalized exact-match and keyword scoring
- Average latency reporting when supplied
- Model leaderboard
- JSON and self-contained HTML reports
- Demo data; no API key, paid service, or server required

## Requirements
Python 3.10+. No third-party packages.

## Run
```bash
python main.py demo
```
Open `reports/latest_report.html` in a browser.

Evaluate your own outputs:
```bash
python main.py evaluate sample_outputs.json
```

Input format:
```json
[
  {
    "case_id": "math-001",
    "category": "math",
    "prompt": "What is 2 + 2?",
    "expected": "4",
    "outputs": {
      "Model A": {"text": "4", "latency_ms": 120},
      "Model B": {"text": "Four", "latency_ms": 180}
    }
  }
]
```

## Scoring
Combined score = 70% normalized exact match + 30% keyword match.
Latency is reported separately. This is a simple baseline heuristic, not a definitive measure of answer quality. Human review is needed for nuanced tasks.

## Roadmap
1. Local model adapters (e.g. Ollama)
2. Human review and pairwise preference scoring
3. Domain-specific benchmark packs
4. Reproducibility, privacy, and export controls
5. UI after validation with real users

## Commercial status
Early prototype only. Do not claim superiority over commercial evaluation platforms until independently validated.
