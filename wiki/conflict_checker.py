"""
Conflict checker: detect data contradictions between MITRE and ETDA sources.
"""

import logging
from dataclasses import dataclass
from typing import List, Dict, Any

from llm.extractor import Extractor


logger = logging.getLogger(__name__)


@dataclass
class Contradiction:
    """A single contradiction between two sources."""
    field: str
    mitre_value: Any
    etda_value: Any
    severity: str  # "high", "medium", "low"
    explanation: str


@dataclass
class ConflictCheckResult:
    """Result of checking an actor's data for contradictions."""
    actor_name: str
    has_contradictions: bool
    contradictions: List[Contradiction]


class ConflictChecker:
    """Detect contradictions between data sources."""

    def __init__(self, extractor: Extractor = None):
        self.extractor = extractor or Extractor()

    def check(self, actor_id: str, unified_actor: Dict[str, Any]) -> ConflictCheckResult:
        """
        Check unified actor record for contradictions.
        Only checks if both MITRE and ETDA are present.
        
        Args:
            actor_id: Group ID or ETDA ID
            unified_actor: Normalized actor dict from normalizer
            
        Returns:
            ConflictCheckResult
        """
        sources = unified_actor.get("sources_present", [])

        # Only check if both sources are present
        if "MITRE" not in sources or "ETDA" not in sources:
            return ConflictCheckResult(
                actor_name=unified_actor.get("primary_name", actor_id),
                has_contradictions=False,
                contradictions=[],
            )

        actor_name = unified_actor.get("primary_name", actor_id)

        # Prepare fields to compare
        mitre_fields = {
            "country": unified_actor.get("country", []),
            "first_seen": unified_actor.get("first_seen"),
            "motivation": unified_actor.get("motivation"),
            "aliases": unified_actor.get("aliases", []),
        }

        etda_fields = {
            "country": unified_actor.get("country", []),
            "first_seen": unified_actor.get("first_seen"),
            "motivation": unified_actor.get("motivation"),
            "aliases": unified_actor.get("aliases", []),
        }

        try:
            # Call LLM to analyze contradictions
            llm_result = self.extractor.check_contradictions(
                actor_name,
                mitre_fields,
                etda_fields,
            )

            has_contradictions = llm_result.get("has_contradictions", False)
            contradictions_raw = llm_result.get("contradictions", [])

            # Parse contradictions into dataclass
            contradictions = []
            for raw in contradictions_raw:
                contradiction = Contradiction(
                    field=raw.get("field", ""),
                    mitre_value=raw.get("mitre_value"),
                    etda_value=raw.get("etda_value"),
                    severity=raw.get("severity", "medium"),
                    explanation=raw.get("explanation", ""),
                )
                contradictions.append(contradiction)

            logger.info(
                f"Conflict check for {actor_name}: "
                f"found={has_contradictions}, "
                f"count={len(contradictions)}"
            )

            return ConflictCheckResult(
                actor_name=actor_name,
                has_contradictions=has_contradictions,
                contradictions=contradictions,
            )

        except Exception as e:
            logger.error(f"Failed to check conflicts for {actor_name}: {e}")
            # Return no contradictions found on error (graceful degradation)
            return ConflictCheckResult(
                actor_name=actor_name,
                has_contradictions=False,
                contradictions=[],
            )

    def format_contradiction_report(self, result: ConflictCheckResult) -> str:
        """
        Format contradiction result as markdown.
        
        Args:
            result: ConflictCheckResult
            
        Returns:
            Markdown report
        """
        if not result.has_contradictions:
            return f"# No contradictions found for {result.actor_name}\n"

        lines = [
            f"# Data Contradictions — {result.actor_name}\n",
            "\n",
            "| Field | MITRE Value | ETDA Value | Severity | Explanation |\n",
            "|-------|-------------|-----------|----------|-------------|\n",
        ]

        for c in result.contradictions:
            mitre_val = str(c.mitre_value).replace("|", "\\|")
            etda_val = str(c.etda_value).replace("|", "\\|")
            explanation = c.explanation.replace("|", "\\|")

            line = f"| {c.field} | {mitre_val} | {etda_val} | {c.severity} | {explanation} |\n"
            lines.append(line)

        lines.extend([
            "\n",
            "---\n",
            "_These contradictions should be resolved by threat intelligence analysts._\n",
        ])

        return "".join(lines)
