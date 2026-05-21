from __future__ import annotations

import csv
import json
from pathlib import Path

from schemas.entities import CanonicalEntity, Relationship


def export_generic_json(entities: list[CanonicalEntity], relationships: list[Relationship], export_dir: Path) -> None:
    export_dir.mkdir(parents=True, exist_ok=True)
    (export_dir / "graph_entities.json").write_text(
        json.dumps([e.model_dump() for e in entities], indent=2), encoding="utf-8"
    )
    (export_dir / "graph_relationships.json").write_text(
        json.dumps([r.model_dump() for r in relationships], indent=2), encoding="utf-8"
    )


def export_cytoscape_json(entities: list[CanonicalEntity], relationships: list[Relationship], export_dir: Path) -> None:
    nodes = [{"data": {"id": e.id, "label": e.name, "type": e.type}} for e in entities]
    edges = [
        {
            "data": {
                "id": f"{r.source_id}-{r.relation_type}-{r.target_id}",
                "source": r.source_id,
                "target": r.target_id,
                "type": r.relation_type,
            }
        }
        for r in relationships
    ]
    payload = {"elements": {"nodes": nodes, "edges": edges}}
    (export_dir / "cytoscape_graph.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")


def export_neo4j_bloom_csv(entities: list[CanonicalEntity], relationships: list[Relationship], export_dir: Path) -> None:
    export_dir.mkdir(parents=True, exist_ok=True)
    with (export_dir / "neo4j_nodes.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "type"])
        for e in entities:
            writer.writerow([e.id, e.name, e.type])

    with (export_dir / "neo4j_relationships.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["source_id", "relation_type", "target_id"])
        for r in relationships:
            writer.writerow([r.source_id, r.relation_type, r.target_id])
