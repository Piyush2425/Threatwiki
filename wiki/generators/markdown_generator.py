from __future__ import annotations

from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from schemas.entities import CanonicalEntity, Relationship


def _entity_bucket(entity_type: str) -> str:
    return {
        "threat_actor": "actors",
        "malware": "malware",
        "tool": "tools",
        "operation": "operations",
    }.get(entity_type, "misc")


def generate_entity_pages(
    entities: list[CanonicalEntity],
    relationships: list[Relationship],
    pages_dir: Path,
    templates_dir: Path,
) -> None:
    env = Environment(
        loader=FileSystemLoader(str(templates_dir)),
        autoescape=select_autoescape(default=False),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template("entity.md.j2")

    entity_by_id = {e.id: e for e in entities}
    rel_index: dict[str, list[Relationship]] = {}
    reverse_rel_index: dict[str, list[Relationship]] = {}
    for rel in relationships:
        rel_index.setdefault(rel.source_id, []).append(rel)
        reverse_rel_index.setdefault(rel.target_id, []).append(rel)

    for entity in entities:
        bucket = _entity_bucket(entity.type)
        target_dir = pages_dir / bucket
        target_dir.mkdir(parents=True, exist_ok=True)
        output = target_dir / f"{entity.id}.md"
        outgoing = rel_index.get(entity.id, [])
        incoming = reverse_rel_index.get(entity.id, [])

        # For actor pages: per-tool actor usage count.
        actor_tool_rows: list[dict[str, object]] = []
        if entity.type == "threat_actor":
            tool_rels = [r for r in outgoing if r.relation_type == "USES" and r.target_type == "tool"]
            for rel in tool_rels:
                users = reverse_rel_index.get(rel.target_id, [])
                actor_ids = sorted(
                    {
                        r.source_id
                        for r in users
                        if r.source_type == "threat_actor" and r.relation_type == "USES"
                    }
                )
                actor_count = len(actor_ids)
                tool_entity = entity_by_id.get(rel.target_id)
                related_actors = []
                for actor_id in actor_ids:
                    if actor_id == entity.id:
                        continue
                    actor_entity = entity_by_id.get(actor_id)
                    related_actors.append(
                        {
                            "actor_id": actor_id,
                            "actor_name": actor_entity.name if actor_entity else actor_id,
                        }
                    )
                related_actors = sorted(related_actors, key=lambda x: str(x["actor_name"]).lower())
                actor_tool_rows.append(
                    {
                        "tool_id": rel.target_id,
                        "tool_name": tool_entity.name if tool_entity else rel.target_id,
                        "actor_count": actor_count,
                        "related_actor_count": max(0, actor_count - 1),
                        "related_actors": related_actors,
                        "related_actors_more_count": max(0, len(related_actors) - 8),
                    }
                )
            actor_tool_rows = sorted(
                actor_tool_rows,
                key=lambda x: (-int(x["actor_count"]), str(x["tool_name"]).lower()),
            )

        # For tool pages: list actors using this tool.
        tool_actor_rows: list[dict[str, str]] = []
        if entity.type == "tool":
            users = [r for r in incoming if r.source_type == "threat_actor" and r.relation_type == "USES"]
            seen = set()
            for rel in users:
                if rel.source_id in seen:
                    continue
                seen.add(rel.source_id)
                actor_entity = entity_by_id.get(rel.source_id)
                tool_actor_rows.append(
                    {
                        "actor_id": rel.source_id,
                        "actor_name": actor_entity.name if actor_entity else rel.source_id,
                    }
                )
            tool_actor_rows = sorted(tool_actor_rows, key=lambda x: str(x["actor_name"]).lower())

        content = template.render(
            entity=entity,
            relationships=outgoing,
            incoming_relationships=incoming,
            actor_tool_rows=actor_tool_rows,
            tool_actor_rows=tool_actor_rows,
        )
        output.write_text(content, encoding="utf-8")


def generate_index_pages(entities: list[CanonicalEntity], pages_dir: Path) -> None:
    (pages_dir / "index.md").write_text(
        "# ThreatWiki\n\nLocal-first CTI knowledge base generated from canonical intelligence entities.\n",
        encoding="utf-8",
    )

    sections = {
        "actors": "threat_actor",
        "malware": "malware",
        "tools": "tool",
        "operations": "operation",
    }

    for section, entity_type in sections.items():
        items = sorted([e for e in entities if e.type == entity_type], key=lambda x: x.name.lower())
        lines = [f"# {section.title()}\n"]
        for item in items:
            lines.append(f"- [{item.name}]({item.id}.md)")
        (pages_dir / section / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
