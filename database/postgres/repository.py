from __future__ import annotations

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from core.normalization.canonical import canonical_id
from database.postgres.models import (
    Actor,
    Alias,
    Country,
    Malware,
    Operation,
    RelationshipModel,
    Sector,
    Tool,
)
from schemas.entities import CanonicalEntity, Relationship


class PostgresRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def upsert_entities(self, entities: list[CanonicalEntity]) -> None:
        # Pass 1: ensure lookup entities exist before FK-bound entities.
        seen_countries: set[str] = set()
        seen_sectors: set[str] = set()
        for e in entities:
            if e.type == "country":
                if e.id in seen_countries:
                    continue
                seen_countries.add(e.id)
                self.session.merge(Country(id=e.id, name=e.name))
            elif e.type == "sector":
                if e.id in seen_sectors:
                    continue
                seen_sectors.add(e.id)
                self.session.merge(Sector(id=e.id, name=e.name))
            elif e.type == "threat_actor" and e.country:
                cid = canonical_id(e.country)
                if cid in seen_countries:
                    continue
                seen_countries.add(cid)
                self.session.merge(Country(id=cid, name=e.country))

        self.session.flush()

        # Pass 2: upsert core entities and aliases.
        seen_alias_ids: set[str] = set()
        seen_entity_keys: set[tuple[str, str]] = set()
        for e in entities:
            entity_key = (e.type, e.id)
            if entity_key in seen_entity_keys:
                continue
            seen_entity_keys.add(entity_key)

            if e.type == "threat_actor":
                self.session.merge(
                    Actor(
                        id=e.id,
                        name=e.name,
                        description=e.description,
                        country_id=canonical_id(e.country) if e.country else None,
                        motivation=e.motivation,
                        references=e.references,
                        provenance=e.provenance,
                    )
                )
            elif e.type == "country":
                self.session.merge(Country(id=e.id, name=e.name))
            elif e.type == "sector":
                self.session.merge(Sector(id=e.id, name=e.name))
            elif e.type == "tool":
                self.session.merge(
                    Tool(
                        id=e.id,
                        name=e.name,
                        description=e.description,
                        references=e.references,
                        provenance=e.provenance,
                    )
                )
            elif e.type == "malware":
                self.session.merge(
                    Malware(
                        id=e.id,
                        name=e.name,
                        description=e.description,
                        references=e.references,
                        provenance=e.provenance,
                    )
                )
            elif e.type == "operation":
                self.session.merge(Operation(id=e.id, name=e.name, description=e.description))

            for alias in e.aliases:
                alias_id = f"{e.id}:{canonical_id(alias)}"
                if alias_id in seen_alias_ids:
                    continue
                seen_alias_ids.add(alias_id)
                self.session.merge(Alias(id=alias_id, entity_id=e.id, entity_type=e.type, alias=alias))

        self.session.commit()

    def upsert_relationships(self, relationships: list[Relationship]) -> None:
        for rel in relationships:
            rid = f"{rel.source_id}|{rel.relation_type}|{rel.target_id}"
            stmt = insert(RelationshipModel).values(
                id=rid,
                source_id=rel.source_id,
                source_type=rel.source_type,
                relation_type=rel.relation_type,
                target_id=rel.target_id,
                target_type=rel.target_type,
                provenance=rel.provenance,
            )
            stmt = stmt.on_conflict_do_update(
                index_elements=[RelationshipModel.id],
                set_=dict(provenance=rel.provenance),
            )
            self.session.execute(stmt)

        self.session.commit()
