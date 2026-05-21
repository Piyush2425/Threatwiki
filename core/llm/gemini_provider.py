from __future__ import annotations

import json
from urllib import parse, request
from urllib.error import HTTPError

from core.llm.base import LLMProvider
from core.settings import settings


class GeminiProvider(LLMProvider):
    def __init__(self) -> None:
        if not settings.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is not set. Add it to .env before using Gemini.")

    def generate(self, prompt: str, *, system_prompt: str | None = None) -> str:
        parts = []
        if system_prompt:
            parts.append({"text": system_prompt})
        parts.append({"text": prompt})

        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": parts,
                }
            ],
            "generationConfig": {
                "temperature": 0.2,
            },
        }

        model = settings.gemini_model.strip()
        if model.startswith("models/"):
            model = model.split("/", 1)[1]
        key = parse.quote(settings.gemini_api_key, safe="")
        url = f"{settings.gemini_base_url}/{model}:generateContent?key={key}"

        req = request.Request(
            url=url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with request.urlopen(req, timeout=settings.llm_timeout_seconds) as resp:
                body = json.loads(resp.read().decode("utf-8"))
        except HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            detail = raw
            try:
                payload = json.loads(raw)
                detail = payload.get("error", {}).get("message", raw)
            except json.JSONDecodeError:
                pass
            raise RuntimeError(
                f"Gemini API request failed ({exc.code} {exc.reason}). "
                f"Check GEMINI_API_KEY/model/access. Details: {detail}"
            ) from exc

        candidates = body.get("candidates") or []
        if not candidates:
            raise RuntimeError(f"Gemini returned no candidates: {body}")

        first = candidates[0]
        content = first.get("content", {})
        parts = content.get("parts", [])
        text_chunks = [p.get("text", "") for p in parts if isinstance(p, dict)]
        text = "\n".join([t for t in text_chunks if t]).strip()
        if not text:
            raise RuntimeError(f"Gemini response missing text payload: {body}")
        return text
