import json
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional

@dataclass
class PublicRecord:
    """The clean, visible data that will be rendered into the Wiki."""
    title: str
    summary: str
    overview: str
    aliases: List[str] = field(default_factory=list)
    country: List[str] = field(default_factory=list)
    motivation: List[str] = field(default_factory=list)
    techniques: List[Dict[str, str]] = field(default_factory=list)
    tools: List[Dict[str, str]] = field(default_factory=list)
    operations: List[Dict[str, str]] = field(default_factory=list)
    references: List[Dict[str, str]] = field(default_factory=list)

@dataclass
class InternalRecord:
    """Private routing and metadata logic strictly for the backend."""
    entity_type: str  # e.g., 'actor', 'technique', 'tool'
    action: str       # e.g., 'create', 'update', 'ignore'
    confidence: float
    route_decision: str
    reasoning: str
    warnings: List[str] = field(default_factory=list)
    review_required: bool = False
    source_provenance: List[str] = field(default_factory=list)

@dataclass
class IngestionPlan:
    """The unified JSON output expected from the LLM."""
    public_record: PublicRecord
    internal_record: InternalRecord

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "IngestionPlan":
        pub = data.get("public_record", {})
        int_rec = data.get("internal_record", {})
        
        public_record = PublicRecord(
            title=pub.get("title", "Unknown"),
            summary=pub.get("summary", ""),
            overview=pub.get("overview", ""),
            aliases=pub.get("aliases", []),
            country=pub.get("country", []),
            motivation=pub.get("motivation", []),
            techniques=pub.get("techniques", []),
            tools=pub.get("tools", []),
            operations=pub.get("operations", []),
            references=pub.get("references", [])
        )
        
        internal_record = InternalRecord(
            entity_type=int_rec.get("entity_type", "unknown"),
            action=int_rec.get("action", "ignore"),
            confidence=float(int_rec.get("confidence", 0.0)),
            route_decision=int_rec.get("route_decision", ""),
            reasoning=int_rec.get("reasoning", ""),
            warnings=int_rec.get("warnings", []),
            review_required=bool(int_rec.get("review_required", False)),
            source_provenance=int_rec.get("source_provenance", [])
        )
        
        return cls(public_record=public_record, internal_record=internal_record)
