from __future__ import annotations

from core.llm.base import LLMProvider
from core.llm.gemini_provider import GeminiProvider
from core.llm.groq_provider import GroqProvider
from core.settings import settings


def get_llm_provider() -> LLMProvider:
    provider = settings.llm_provider.lower().strip()
    if provider == "groq":
        return GroqProvider()
    if provider == "gemini":
        return GeminiProvider()
    raise ValueError(f"Unsupported LLM_PROVIDER '{settings.llm_provider}'. Supported: groq, gemini")
