from __future__ import annotations

from schemas.entities import CanonicalEntity
from core.relationships.extractor import extract_relationships


def test_actor_relationship_extraction() -> None:
    actor = CanonicalEntity(
        id="alphv",
        type="threat_actor",
        name="ALPHV",
        aliases=["BlackCat"],
        country="Unknown",
        tools=["Mimikatz"],
        malware=["BlackCat Ransomware"],
        operations=["Operation Test"],
        sectors=["Finance"],
        references=["https://example.com"],
        provenance={"source": "test"},
    )

    rels = extract_relationships([actor])
    assert any(r.relation_type == "USES" and r.target_type == "tool" for r in rels)
    assert any(r.relation_type == "TARGETS" and r.target_type == "sector" for r in rels)
    assert any(r.relation_type == "OPERATES_IN" and r.target_type == "country" for r in rels)
