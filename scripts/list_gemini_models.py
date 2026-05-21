from __future__ import annotations

import json
import os
import urllib.request
from urllib.error import HTTPError

from dotenv import load_dotenv


def main() -> int:
    load_dotenv()
    key = (os.getenv("GEMINI_API_KEY") or "").strip()
    base = (os.getenv("GEMINI_BASE_URL") or "https://generativelanguage.googleapis.com/v1beta/models").rstrip("/")
    if not key:
        print("GEMINI_API_KEY missing")
        return 2

    url = f"{base}?key={key}"
    req = urllib.request.Request(url)

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.reason}")
        print(exc.read().decode("utf-8", errors="replace"))
        return 1

    models = payload.get("models", [])
    if not models:
        print("No models returned")
        return 1

    print("Available models supporting generateContent:")
    for m in models:
        methods = m.get("supportedGenerationMethods", [])
        if "generateContent" in methods:
            print("-", m.get("name", ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
