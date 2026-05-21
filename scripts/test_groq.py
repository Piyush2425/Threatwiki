from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

from dotenv import load_dotenv


def main() -> int:
    load_dotenv()

    base_url = os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1").rstrip("/")
    api_key = (os.getenv("GROQ_API_KEY") or "").strip()
    model = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

    if not api_key:
        print("FAIL: GROQ_API_KEY is empty in .env")
        return 2

    # 1) Basic auth test: list models
    models_url = f"{base_url}/models"
    req = urllib.request.Request(models_url, headers={"Authorization": f"Bearer {api_key}"})

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            models = [m.get("id") for m in payload.get("data", []) if isinstance(m, dict)]
            print(f"PASS: /models reachable. Found {len(models)} models.")
            if model in models:
                print(f"PASS: configured model '{model}' is available.")
            else:
                print(f"WARN: configured model '{model}' not found in returned model list.")
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        print(f"FAIL: HTTP {exc.code} {exc.reason}")
        print(raw)
        return 1
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL: request error: {exc}")
        return 1

    # 2) Chat completion smoke test
    chat_url = f"{base_url}/chat/completions"
    body = {
        "model": model,
        "messages": [{"role": "user", "content": "Reply with exactly: OK"}],
        "temperature": 0,
    }
    chat_req = urllib.request.Request(
        chat_url,
        data=json.dumps(body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(chat_req, timeout=45) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            text = payload["choices"][0]["message"]["content"].strip()
            print("PASS: chat completion endpoint reachable.")
            print(f"MODEL_REPLY: {text}")
            return 0
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        print(f"FAIL: chat HTTP {exc.code} {exc.reason}")
        print(raw)
        return 1
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL: chat request error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
