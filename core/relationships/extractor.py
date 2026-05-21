from __future__ import annotations

from core.normalization.canonical import canonical_id
from schemas.entities import CanonicalEntity, Relationship


def _lookup_key(value: str) -> str:
    return canonical_id(value)


def _build_entity_lookup(entities: list[CanonicalEntity]) -> dict[tuple[str, str], str]:
    lookup: dict[tuple[str, str], str] = {}
    for e in entities:
        lookup[(e.type, _lookup_key(e.name))] = e.id
        for alias in e.aliases:
            lookup[(e.type, _lookup_key(alias))] = e.id
    return lookup


def _resolve_target_id(
    lookup: dict[tuple[str, str], str],
    target_type: str,
    value: str,
) -> str:
    key = (target_type, _lookup_key(value))
    return lookup.get(key, canonical_id(value))


def extract_relationships(entities: list[CanonicalEntity]) -> list[Relationship]:
    rels: list[Relationship] = []
    lookup = _build_entity_lookup(entities)

    for e in entities:
        if e.type != "threat_actor":
            continue

        for tool in e.tools:
            rels.append(
                Relationship(
                    source_id=e.id,
                    source_type="threat_actor",
                    relation_type="USES",
                    target_id=_resolve_target_id(lookup, "tool", tool),
                    target_type="tool",
                    provenance=e.provenance,
                )
            )

        for mw in e.malware:
            rels.append(
                Relationship(
                    source_id=e.id,
                    source_type="threat_actor",
                    relation_type="USES",
                    target_id=_resolve_target_id(lookup, "malware", mw),
                    target_type="malware",
                    provenance=e.provenance,
                )
            )

        for op in e.operations:
            rels.append(
                Relationship(
                    source_id=e.id,
                    source_type="threat_actor",
                    relation_type="RELATED_TO",
                    target_id=_resolve_target_id(lookup, "operation", op),
                    target_type="operation",
                    provenance=e.provenance,
                )
            )

        for sector in e.sectors:
            rels.append(
                Relationship(
                    source_id=e.id,
                    source_type="threat_actor",
                    relation_type="TARGETS",
                    target_id=_resolve_target_id(lookup, "sector", sector),
                    target_type="sector",
                    provenance=e.provenance,
                )
            )

        if e.country:
            rels.append(
                Relationship(
                    source_id=e.id,
                    source_type="threat_actor",
                    relation_type="OPERATES_IN",
                    target_id=_resolve_target_id(lookup, "country", e.country),
                    target_type="country",
                    provenance=e.provenance,
                )
            )

        for alias in e.aliases:
            target_id = _resolve_target_id(lookup, "threat_actor", alias)
            if target_id == e.id:
                continue
            rels.append(
                Relationship(
                    source_id=e.id,
                    source_type="threat_actor",
                    relation_type="RELATED_TO",
                    target_id=target_id,
                    target_type="threat_actor",
                    provenance=e.provenance,
                )
            )

    # deduplicate relation records
    unique: dict[tuple[str, str, str, str, str], Relationship] = {}
    for r in rels:
        key = (r.source_id, r.source_type, r.relation_type, r.target_id, r.target_type)
        unique[key] = r
    return list(unique.values())
