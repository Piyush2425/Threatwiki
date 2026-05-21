from __future__ import annotations

from collections.abc import Iterable
import json

from database.neo4j.client import get_driver
from schemas.entities import CanonicalEntity, Relationship

NODE_LABELS = {
    "threat_actor": "ThreatActor",
    "malware": "Malware",
    "tool": "Tool",
    "technique": "Technique",
    "sector": "Sector",
    "country": "Country",
    "operation": "Operation",
}

ALLOWED_RELS = {"USES", "TARGETS", "RELATED_TO", "AFFILIATE_OF", "OPERATES_IN", "USES_TECHNIQUE"}


def merge_entities(entities: Iterable[CanonicalEntity]) -> None:
    driver = get_driver()
    with driver.session() as session:
        for e in entities:
            label = NODE_LABELS.get(e.type)
            if not label:
                continue
            query = (
                f"MERGE (n:{label} {{id: $id}}) "
                "SET n.name = $name, n.type = $type, n.aliases = $aliases, n.references = $references"
            )
            session.run(query, id=e.id, name=e.name, type=e.type, aliases=e.aliases, references=e.references)
    driver.close()


def merge_relationships(relationships: Iterable[Relationship]) -> None:
    driver = get_driver()
    with driver.session() as session:
        for rel in relationships:
            if rel.relation_type not in ALLOWED_RELS:
                continue
            src_label = NODE_LABELS.get(rel.source_type)
            tgt_label = NODE_LABELS.get(rel.target_type)
            if not src_label or not tgt_label:
                continue
            query = (
                f"MATCH (a:{src_label} {{id: $source_id}}), (b:{tgt_label} {{id: $target_id}}) "
                f"MERGE (a)-[r:{rel.relation_type}]->(b) "
                "SET r.provenance = $provenance"
            )
            session.run(
                query,
                source_id=rel.source_id,
                target_id=rel.target_id,
                provenance=json.dumps(rel.provenance, ensure_ascii=False),
            )
    driver.close()
