from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


EntityType = Literal[
    "threat_actor",
    "malware",
    "tool",
    "operation",
    "country",
    "sector",
    "technique",
]


class CanonicalEntity(BaseModel):
    id: str
    type: EntityType
    name: str
    aliases: list[str] = Field(default_factory=list)
    description: str | None = None
    country: str | None = None
    motivation: list[str] = Field(default_factory=list)
    tools: list[str] = Field(default_factory=list)
    operations: list[str] = Field(default_factory=list)
    sectors: list[str] = Field(default_factory=list)
    malware: list[str] = Field(default_factory=list)
    techniques: list[str] = Field(default_factory=list)
    references: list[str] = Field(default_factory=list)
    attributes: dict[str, Any] = Field(default_factory=dict)
    provenance: dict[str, Any] = Field(default_factory=dict)


class Relationship(BaseModel):
    source_id: str
    source_type: EntityType
    relation_type: str
    target_id: str
    target_type: EntityType
    provenance: dict[str, Any] = Field(default_factory=dict)
