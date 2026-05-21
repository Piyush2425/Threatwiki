from __future__ import annotations

from neo4j import GraphDatabase

from core.settings import settings


def get_driver():
    return GraphDatabase.driver(
        settings.neo4j_uri,
        auth=(settings.neo4j_user, settings.neo4j_password),
    )
