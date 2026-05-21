from __future__ import annotations

import hashlib
import re


def canonical_id(value: str) -> str:
    text = value.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-+", "-", text)
    text = text.strip("-")
    if len(text) <= 96:
        return text

    digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]
    prefix = text[:83].rstrip("-")
    return f"{prefix}-{digest}"


def normalize_aliases(name: str, aliases: list[str]) -> list[str]:
    dedup: dict[str, str] = {}
    for candidate in [name, *aliases]:
        if not candidate:
            continue
        key = candidate.strip().lower()
        if key and key not in dedup:
            dedup[key] = candidate.strip()
    result = [v for k, v in dedup.items() if k != name.strip().lower()]
    return result
