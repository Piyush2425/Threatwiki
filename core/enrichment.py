from __future__ import annotations

import json
from pathlib import Path

from core.llm.factory import get_llm_provider
from schemas.entities import CanonicalEntity


def enrich_entities(entities: list[CanonicalEntity], out_path: Path, limit: int = 25) -> None:
    provider = get_llm_provider()
    enriched: list[dict] = []

    for entity in entities[: max(limit, 0)]:
        prompt = (
            "You are a CTI analyst. Produce strict JSON with keys "
            "summary, likely_objectives, confidence, suggested_tags. "
            "Use concise neutral language.\n\n"
            f"Entity Type: {entity.type}\n"
            f"Entity Name: {entity.name}\n"
            f"Aliases: {', '.join(entity.aliases) if entity.aliases else 'None'}\n"
            f"Description: {entity.description or 'N/A'}\n"
            f"References: {', '.join(entity.references[:6]) if entity.references else 'None'}"
        )
        response = provider.generate(prompt, system_prompt="Return JSON only.")
        enriched.append(
            {
                "id": entity.id,
                "type": entity.type,
                "name": entity.name,
                "llm_enrichment": response,
            }
        )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(enriched, indent=2, ensure_ascii=False), encoding="utf-8")


def summarize_entity(entity: CanonicalEntity) -> str:
    provider = get_llm_provider()
    prompt = (
        "Summarize this CTI entity in <=120 words with 3 bullets: "
        "profile, known tooling, and intel caveats.\n\n"
        f"Type: {entity.type}\n"
        f"Name: {entity.name}\n"
        f"Aliases: {entity.aliases}\n"
        f"Description: {entity.description or 'N/A'}\n"
        f"References: {entity.references[:8]}"
    )
    return provider.generate(prompt)


def nl_search(entities: list[CanonicalEntity], query: str, top_k: int = 10) -> list[dict]:
    provider = get_llm_provider()
    candidates = entities[:1500]
    catalog = [
        {
            "id": e.id,
            "type": e.type,
            "name": e.name,
            "aliases": e.aliases[:5],
            "description": (e.description or "")[:220],
        }
        for e in candidates
    ]
    prompt = (
        "Given the user query and CTI entity catalog, return strict JSON array of up to "
        f"{top_k} best matches. Each item: id, reason.\n\n"
        f"Query: {query}\n\n"
        f"Catalog: {json.dumps(catalog, ensure_ascii=False)}"
    )
    response = provider.generate(prompt, system_prompt="Return JSON only.")
    return json.loads(response)
