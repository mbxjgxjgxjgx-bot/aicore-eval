import argparse
from pathlib import Path
from aicore_eval.engine import evaluate_file, run_demo
from aicore_eval.report import write_reports

def main():
    parser = argparse.ArgumentParser(description="AICore Eval - offline model evaluation MVP")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="Run the included offline demo")
    lv = sub.add_parser("live", help="Run test cases on real Ollama models")
    lv.add_argument("models", nargs="*", default=["qwen2.5:3b", "llama3.2:1b"], help="Ollama model names")
    ev = sub.add_parser("evaluate", help="Evaluate a JSON file")
    ev.add_argument("input", help="Path to input JSON")
    args = parser.parse_args()
    if args.command == "live":
        from aicore_eval.live_run import run_live
        results = run_live(args.models)
    elif args.command == "demo":
        results = run_demo()
    else:
        results = evaluate_file(Path(args.input))
    paths = write_reports(results, Path("reports"))
    print(f"Evaluated {results['summary']['case_count']} cases.")
    print(f"JSON report: {paths['json']}")
    print(f"HTML report: {paths['html']}")

if __name__ == "__main__":
    main()
