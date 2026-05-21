from __future__ import annotations

import argparse
import json
import logging
import subprocess
from pathlib import Path

from core.logging import configure_logging
from core.enrichment import enrich_entities, nl_search, summarize_entity
from core.normalization.entities import normalize_actor, normalize_simple
from core.relationships.extractor import extract_relationships
from core.settings import settings
from database.neo4j.ingest import merge_entities, merge_relationships
from database.postgres.models import Base
from database.postgres.repository import PostgresRepository
from database.postgres.session import engine, get_session
from graph.exports import export_cytoscape_json, export_generic_json, export_neo4j_bloom_csv
from parsers.etda_actor_parser import ETDAActorParser
from parsers.etda_malware_parser import ETDAMalwareParser
from parsers.etda_tool_parser import ETDAToolParser
from schemas.entities import CanonicalEntity, Relationship
from wiki.generators.markdown_generator import generate_entity_pages, generate_index_pages

logger = logging.getLogger(__name__)


def _find_raw_file(pattern: str) -> Path | None:
    matches = sorted(settings.raw_data_dir.rglob(pattern))
    for m in matches:
        if m.is_file():
            return m
    return None


def _load_entities_from_processed() -> tuple[list[CanonicalEntity], list[Relationship]]:
    entities_path = settings.processed_data_dir / "canonical_entities.json"
    relationships_path = settings.processed_data_dir / "relationships.json"

    entities = [CanonicalEntity.model_validate(item) for item in json.loads(entities_path.read_text(encoding="utf-8"))]
    relationships = [
        Relationship.model_validate(item) for item in json.loads(relationships_path.read_text(encoding="utf-8"))
    ]
    return entities, relationships


def normalize() -> None:
    settings.processed_data_dir.mkdir(parents=True, exist_ok=True)

    actors_path = _find_raw_file("Threat Group Card - All groups.json")
    tools_path = _find_raw_file("Threat Group Card - All tools.json")
    malware_path = _find_raw_file("Threat Group Card - All malware.json")

    entities: list[CanonicalEntity] = []

    if actors_path and actors_path.exists():
        for record in ETDAActorParser(actors_path).parse():
            entities.append(normalize_actor(record, source_name=actors_path.name))
    else:
        logger.warning("Actor dataset not found under %s", settings.raw_data_dir)

    if tools_path and tools_path.exists():
        for record in ETDAToolParser(tools_path).parse():
            entities.append(normalize_simple(record, entity_type="tool", source_name=tools_path.name))
    else:
        logger.warning("Tool dataset not found under %s", settings.raw_data_dir)

    if malware_path and malware_path.exists():
        for record in ETDAMalwareParser(malware_path).parse():
            entities.append(normalize_simple(record, entity_type="malware", source_name=malware_path.name))

    relationships = extract_relationships(entities)

    (settings.processed_data_dir / "canonical_entities.json").write_text(
        json.dumps([e.model_dump() for e in entities], indent=2), encoding="utf-8"
    )
    (settings.processed_data_dir / "relationships.json").write_text(
        json.dumps([r.model_dump() for r in relationships], indent=2), encoding="utf-8"
    )

    logger.info("Normalization complete: %s entities, %s relationships", len(entities), len(relationships))


def load_postgres() -> None:
    Base.metadata.create_all(engine)
    entities, relationships = _load_entities_from_processed()
    with get_session() as session:
        repo = PostgresRepository(session)
        repo.upsert_entities(entities)
        repo.upsert_relationships(relationships)
    logger.info("PostgreSQL load complete")


def load_neo4j() -> None:
    entities, relationships = _load_entities_from_processed()
    merge_entities(entities)
    merge_relationships(relationships)
    logger.info("Neo4j load complete")


def generate_wiki() -> None:
    entities, relationships = _load_entities_from_processed()
    generate_entity_pages(entities, relationships, settings.wiki_pages_dir, Path("wiki/templates"))
    generate_index_pages(entities, settings.wiki_pages_dir)
    logger.info("Wiki generation complete")


def export_graph() -> None:
    settings.exports_data_dir.mkdir(parents=True, exist_ok=True)
    entities, relationships = _load_entities_from_processed()
    export_generic_json(entities, relationships, settings.exports_data_dir)
    export_cytoscape_json(entities, relationships, settings.exports_data_dir)
    export_neo4j_bloom_csv(entities, relationships, settings.exports_data_dir)
    logger.info("Graph export complete")


def build_site() -> None:
    subprocess.run(["python", "-m", "mkdocs", "build"], check=True)
    logger.info("MkDocs site build complete")


def run_enrichment(limit: int = 25) -> None:
    entities, _ = _load_entities_from_processed()
    output = settings.processed_data_dir / "enriched_entities.json"
    enrich_entities(entities, output, limit=limit)
    logger.info("LLM enrichment complete: %s", output)


def run_summarize(entity_id: str) -> None:
    entities, _ = _load_entities_from_processed()
    target = next((e for e in entities if e.id == entity_id), None)
    if not target:
        raise ValueError(f"Entity '{entity_id}' not found in processed entities.")
    summary = summarize_entity(target)
    print(summary)


def run_nl_search(query: str, top_k: int = 10) -> None:
    entities, _ = _load_entities_from_processed()
    results = nl_search(entities, query=query, top_k=top_k)
    print(json.dumps(results, indent=2, ensure_ascii=False))


def main() -> None:
    configure_logging()

    parser = argparse.ArgumentParser(description="ThreatWiki pipeline")
    parser.add_argument(
        "command",
        choices=[
            "normalize",
            "load-postgres",
            "load-neo4j",
            "generate-wiki",
            "export-graph",
            "build-site",
            "enrich",
            "summarize",
            "nl-search",
        ],
    )
    parser.add_argument("--entity-id", default=None, help="Entity ID for summarize command.")
    parser.add_argument("--query", default=None, help="Natural-language query for nl-search command.")
    parser.add_argument("--top-k", type=int, default=10, help="Max results for nl-search command.")
    parser.add_argument("--limit", type=int, default=25, help="Max entities for enrich command.")
    args = parser.parse_args()

    command_map = {
        "normalize": normalize,
        "load-postgres": load_postgres,
        "load-neo4j": load_neo4j,
        "generate-wiki": generate_wiki,
        "export-graph": export_graph,
        "build-site": build_site,
        "enrich": lambda: run_enrichment(limit=args.limit),
        "summarize": lambda: run_summarize(entity_id=args.entity_id or ""),
        "nl-search": lambda: run_nl_search(query=args.query or "", top_k=args.top_k),
    }
    if args.command == "summarize" and not args.entity_id:
        raise ValueError("--entity-id is required for summarize")
    if args.command == "nl-search" and not args.query:
        raise ValueError("--query is required for nl-search")
    command_map[args.command]()


if __name__ == "__main__":
    main()
