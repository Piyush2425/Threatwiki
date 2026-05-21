from __future__ import annotations

from typing import Any

from core.normalization.canonical import canonical_id, normalize_aliases
from schemas.entities import CanonicalEntity


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(x).strip() for x in value if str(x).strip()]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def normalize_actor(record: dict[str, Any], source_name: str) -> CanonicalEntity:
    name = str(record["name"]).strip()
    aliases = normalize_aliases(name, _as_list(record.get("aliases")))
    return CanonicalEntity(
        id=canonical_id(name),
        type="threat_actor",
        name=name,
        aliases=aliases,
        description=record.get("description"),
        country=record.get("country") or "Unknown",
        motivation=_as_list(record.get("motivation")),
        tools=_as_list(record.get("tools")),
        malware=_as_list(record.get("malware")),
        operations=_as_list(record.get("operations")),
        sectors=_as_list(record.get("sectors")),
        references=_as_list(record.get("references")),
        provenance={"source": source_name},
    )


def normalize_simple(record: dict[str, Any], entity_type: str, source_name: str) -> CanonicalEntity:
    name = str(record["name"]).strip()
    aliases = normalize_aliases(name, _as_list(record.get("aliases")))
    return CanonicalEntity(
        id=canonical_id(name),
        type=entity_type,  # type: ignore[arg-type]
        name=name,
        aliases=aliases,
        description=record.get("description"),
        references=_as_list(record.get("references")),
        provenance={"source": source_name},
    )
