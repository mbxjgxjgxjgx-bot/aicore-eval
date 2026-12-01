# AICore Eval - Live Mode

Evaluate real language models running locally on Ollama. Free, offline, no API keys.

## Requirements
- Python 3
- Ollama installed and running
- Models pulled, for example:
  - ollama pull qwen2.5:3b
  - ollama pull llama3.2:1b

## Run
python main.py live
python main.py live qwen2.5:3b llama3.2:1b

Reports are written to reports/latest_report.html and reports/latest_report.json.

## Add or edit tests
Edit tests_suite.json. Each test has: case_id, category, prompt, expected.
Category "instruction_following" requires an exact match; other categories
get full credit if the expected answer appears as a whole word in the output.

## Metrics
- Score per test (0 to 1)
- Average score per model
- Average latency (ms)

## Add a new model
ollama pull <model-name>
python main.py live <model-name>

## Current files
- aicore_eval/ollama_client.py : connects to Ollama
- aicore_eval/live_run.py      : runs tests on real models
- aicore_eval/metrics_v2.py    : improved scoring
- tests_suite.json             : the test cases