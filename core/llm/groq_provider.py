from __future__ import annotations

import json
from urllib.error import HTTPError
from urllib import request

from core.llm.base import LLMProvider
from core.settings import settings


class GroqProvider(LLMProvider):
    def __init__(self) -> None:
        if not settings.groq_api_key:
            raise ValueError("GROQ_API_KEY is not set. Add it to .env before using LLM commands.")

    def generate(self, prompt: str, *, system_prompt: str | None = None) -> str:
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        payload = {
            "model": settings.llm_model,
            "messages": messages,
            "temperature": 0.2,
        }
        data = json.dumps(payload).encode("utf-8")
        req = request.Request(
            url=f"{settings.groq_base_url}/chat/completions",
            data=data,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {settings.groq_api_key}",
            },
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
                f"Groq API request failed ({exc.code} {exc.reason}). "
                f"Check GROQ_API_KEY/model/access. Details: {detail}"
            ) from exc
        return body["choices"][0]["message"]["content"].strip()
