import json
import time
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434"


def ask_model(model: str, prompt: str, timeout: int = 120) -> dict:
    """Send one prompt to a local Ollama model.

    Returns {"text": ..., "latency_ms": ...}.
    On failure, returns {"text": "", "latency_ms": None, "error": ...}.
    """
    payload = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0},
    }).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL + "/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
    )

    start = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return {"text": "", "latency_ms": None, "error": str(exc)}

    latency_ms = round((time.perf_counter() - start) * 1000, 1)
    return {"text": data.get("response", "").strip(), "latency_ms": latency_ms}