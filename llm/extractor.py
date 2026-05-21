"""
LLM extractor: calls OllamaClient with prompts and parses responses.
"""

import json
import logging
from dataclasses import dataclass
from typing import Dict, Any, Optional

from llm.ollama_client import OllamaClient, LLMParseError
from llm import prompts
import config


logger = logging.getLogger(__name__)


@dataclass
class ExtractedMetadata:
    """Parsed metadata extracted from LLM response."""
    summary_one_liner: str
    overview_paragraph: str
    key_capabilities: list
    sophistication_level: int
    sophistication_reasoning: str
    attribution_confidence: str
    attribution_reasoning: str
    tags: list
    tactic_summary: dict
    data_gaps: list


class Extractor:
    """Extract structured data from LLM responses."""

    def __init__(self, client: Optional[OllamaClient] = None):
        self.client = client or OllamaClient()

    def extract_metadata(self, unified_actor: Dict[str, Any]) -> ExtractedMetadata:
        """
        Extract structured metadata from unified actor record.
        
        Args:
            unified_actor: Normalized actor dict from normalizer
            
        Returns:
            ExtractedMetadata dataclass
            
        Raises:
            LLMParseError: If LLM response cannot be parsed
            OllamaUnavailableError: If Ollama is unavailable
        """
        actor_json = json.dumps(unified_actor, indent=2)
        
        # Truncate if necessary
        if len(actor_json) > config.MAX_INPUT_CHARS:
            actor_json = actor_json[:config.MAX_INPUT_CHARS] + "\n[TRUNCATED]"

        try:
            fast_client = OllamaClient(base_url=self.client.base_url, model=self.client.model)
            fast_client.timeout = min(self.client.timeout, 20)
            fast_client.max_retries = 1
            fast_client.retry_backoff = [0]

            result = fast_client.generate_json(
                prompts.EXTRACT_METADATA_SYSTEM,
                prompts.EXTRACT_METADATA.format(unified_actor_json=actor_json)
            )

            # Map response to dataclass
            metadata = ExtractedMetadata(
                summary_one_liner=result.get("summary_one_liner", ""),
                overview_paragraph=result.get("overview_paragraph", ""),
                key_capabilities=result.get("key_capabilities", []),
                sophistication_level=result.get("sophistication_level", 3),
                sophistication_reasoning=result.get("sophistication_reasoning", ""),
                attribution_confidence=result.get("attribution_confidence", "medium"),
                attribution_reasoning=result.get("attribution_reasoning", ""),
                tags=result.get("tags", []),
                tactic_summary=result.get("tactic_summary", {}),
                data_gaps=result.get("data_gaps", []),
            )

            logger.info(
                f"Extracted metadata for actor: "
                f"sophistication={metadata.sophistication_level}, "
                f"confidence={metadata.attribution_confidence}"
            )

            return metadata

        except Exception as e:
            logger.error(f"Failed to extract metadata: {e}")
            return self._build_fallback_metadata(unified_actor)

    def generate_article(self, actor_name: str, 
                        article_context: Dict[str, Any]) -> str:
        """
        Generate markdown article from context.
        
        Args:
            actor_name: Name of the actor
            article_context: Dict with unified data + metadata
            
        Returns:
            Markdown article as string
            
        Raises:
            OllamaUnavailableError: If Ollama is unavailable
        """
        context_json = json.dumps(article_context, indent=2)
        
        # Truncate if necessary
        if len(context_json) > config.MAX_INPUT_CHARS:
            context_json = context_json[:config.MAX_INPUT_CHARS] + "\n[TRUNCATED]"

        # Build format kwargs
        aliases = ", ".join(article_context.get("aliases", []))
        country = ", ".join(article_context.get("country", [])) or "Unknown"
        motivation = ", ".join(article_context.get("motivation", [])) if article_context.get("motivation") else "Unknown"
        first_seen = article_context.get("first_seen", "Unknown")
        last_seen = article_context.get("last_seen", "Present")
        sophistication = article_context.get("sophistication", 3)
        sophistication_display = f"{'★' * int(sophistication)}/{5}"
        confidence = article_context.get("attribution_confidence", "medium")
        sources = ", ".join(article_context.get("sources_present", []))
        target_sectors = ", ".join(article_context.get("target_sectors", [])) or "Not publicly documented"
        target_countries = ", ".join(article_context.get("target_countries", [])) or "Not publicly documented"
        group_id = article_context.get("group_id")
        uuid = article_context.get("uuid")
        from datetime import datetime
        timestamp = datetime.utcnow().isoformat()
        active_range = f"{first_seen} – {last_seen or 'Present'}"

        prompt_user = prompts.GENERATE_ARTICLE.format(
            actor_name=actor_name,
            article_context_json=context_json,
            aliases=aliases or "None",
            country=country,
            motivation=motivation,
            active_range=active_range,
            sophistication_display=sophistication_display,
            confidence=confidence,
            sources_present=sources,
            observed_sectors=target_sectors,
            observed_countries=target_countries,
            timestamp=timestamp,
            group_id=group_id or "N/A",
            uuid=uuid or "N/A",
        )

        try:
            fast_client = OllamaClient(base_url=self.client.base_url, model=self.client.model)
            fast_client.timeout = min(self.client.timeout, 20)
            fast_client.max_retries = 1
            fast_client.retry_backoff = [0]

            article = fast_client.generate(
                prompts.GENERATE_ARTICLE_SYSTEM,
                prompt_user,
                config.ARTICLE_TEMPERATURE
            )

            logger.info(
                f"Generated article for {actor_name}: "
                f"{len(article)} chars"
            )

            return article

        except Exception as e:
            logger.error(f"Failed to generate article: {e}")
            return self._build_fallback_article(actor_name, article_context)

    def update_technique_page(self, existing_content: str, actor_name: str,
                             group_id: Optional[str], description: str) -> str:
        """
        Update technique page to add known user.
        
        Args:
            existing_content: Current page markdown
            actor_name: Name of actor using this technique
            group_id: MITRE group ID (for citation)
            description: How the actor uses this technique
            
        Returns:
            Updated markdown
        """
        prompt_user = prompts.UPDATE_TECHNIQUE_PAGE.format(
            existing_content=existing_content,
            actor_name=actor_name,
            group_id=group_id or "ETDA",
            description=description[:200],  # Truncate to 200 chars
        )

        try:
            fast_client = OllamaClient(base_url=self.client.base_url, model=self.client.model)
            fast_client.timeout = min(self.client.timeout, 15)
            fast_client.max_retries = 1
            fast_client.retry_backoff = [0]

            updated = fast_client.generate(
                prompts.UPDATE_TECHNIQUE_PAGE_SYSTEM,
                prompt_user,
                config.ARTICLE_TEMPERATURE
            )

            logger.info(f"Updated technique page for {actor_name}")
            return updated

        except Exception as e:
            logger.error(f"Failed to update technique page: {e}")
            return self._build_fallback_technique_page(existing_content, actor_name)

    def check_contradictions(self, actor_name: str, 
                            mitre_fields: Dict[str, Any],
                            etda_fields: Dict[str, Any]) -> Dict[str, Any]:
        """
        Check for contradictions between MITRE and ETDA data.
        
        Args:
            actor_name: Name of actor
            mitre_fields: Dict of MITRE fields
            etda_fields: Dict of ETDA fields
            
        Returns:
            Dict with has_contradictions bool and list of contradictions
            
        Raises:
            LLMParseError: If response cannot be parsed
        """
        mitre_str = json.dumps(mitre_fields, indent=2)
        etda_str = json.dumps(etda_fields, indent=2)

        prompt_user = prompts.CHECK_CONTRADICTIONS.format(
            mitre_fields=mitre_str,
            etda_fields=etda_str,
            actor_name=actor_name,
        )

        try:
            fast_client = OllamaClient(base_url=self.client.base_url, model=self.client.model)
            fast_client.timeout = min(self.client.timeout, 15)
            fast_client.max_retries = 1
            fast_client.retry_backoff = [0]

            result = fast_client.generate_json(
                prompts.CHECK_CONTRADICTIONS_SYSTEM,
                prompt_user
            )

            logger.info(
                f"Checked contradictions for {actor_name}: "
                f"found={result.get('has_contradictions', False)}"
            )

            return result

        except Exception as e:
            logger.error(f"Failed to check contradictions: {e}")
            return {"has_contradictions": False, "contradictions": []}

    def _build_fallback_article(self, actor_name: str, article_context: Dict[str, Any]) -> str:
        """Build a deterministic markdown article when LLM generation fails."""
        aliases = ", ".join(article_context.get("aliases", [])) or "None"
        country = ", ".join(article_context.get("country", [])) or "Unknown"
        motivation = ", ".join(article_context.get("motivation", [])) if article_context.get("motivation") else "Unknown"
        first_seen = article_context.get("first_seen", "Unknown")
        last_seen = article_context.get("last_seen", "Present") or "Present"
        sophistication = int(article_context.get("sophistication", 3) or 3)
        stars = "★" * max(1, min(5, sophistication))
        sources = ", ".join(article_context.get("sources_present", [])) or "Unknown"
        summary = article_context.get("summary_one_liner") or article_context.get("summary") or "No summary available."
        overview = article_context.get("overview_paragraph") or article_context.get("descriptions", {}).get("mitre") or article_context.get("descriptions", {}).get("etda") or "No overview available."

        lines = [
            f"# {actor_name}",
            "",
            f"> **Also known as:** {aliases}",
            f"> **Country:** {country} | **Motivation:** {motivation}",
            f"> **Active:** {first_seen} – {last_seen}",
            f"> **Sophistication:** {stars}/5 | **Attribution:** {article_context.get('attribution_confidence', 'medium')}",
            f"> **Sources:** {sources}",
            "",
            "---",
            "",
            "## Overview",
            summary,
            "",
            overview,
            "",
            "## Attribution",
            "| Attribute | Value | Confidence | Source |",
            "|-----------|-------|------------|--------|",
            f"| Country | {country} | {article_context.get('country_source', 'Unknown')} | Sources |",
            f"| Sponsor | {article_context.get('sponsor') or 'Unknown'} | Unknown | Sources |",
            f"| Motivation | {motivation} | ETDA | Sources |",
            f"| Active Since | {first_seen} | MITRE/ETDA | Sources |",
            "",
            "## Tactics, Techniques & Procedures",
            "No technique detail was generated because the local model did not return in time.",
            "",
            "## Tools & Malware",
            "No tool or malware detail was generated because the local model did not return in time.",
            "",
            "## Operations & Campaigns",
            "No specific campaigns are publicly documented in the available sources for this actor.",
            "",
            "## Target Profile",
            f"**Sectors:** {', '.join(article_context.get('target_sectors', [])) or 'Not publicly documented'}",
            f"**Countries:** {', '.join(article_context.get('target_countries', [])) or 'Not publicly documented'}",
            "",
            "## Timeline",
            "- Timeline data was not generated because the local model timed out.",
            "",
            "## References",
        ]

        references = article_context.get("references", [])
        if references:
            for index, reference in enumerate(references, start=1):
                title = reference.get("title") or reference.get("source") or "Reference"
                url = reference.get("url", "")
                source = reference.get("source", "Unknown")
                lines.append(f"[{index}] {title} — {url} (Source: {source})")
        else:
            lines.append("No references available.")

        lines.extend([
            "",
            "---",
            f"*Generated by ThreatWiki on {article_context.get('timestamp', '')}*",
            f"*Raw data: {article_context.get('group_id', 'N/A')} | ETDA UUID: {article_context.get('uuid', 'N/A')}*",
        ])

        return "\n".join(lines)

    def _build_fallback_technique_page(self, existing_content: str, actor_name: str) -> str:
        """Append a known user line when the LLM cannot update the page."""
        if f"- {actor_name}" in existing_content or f"- **{actor_name}" in existing_content:
            return existing_content

        if "## Known Users" in existing_content:
            return existing_content.rstrip() + f"\n- {actor_name}\n"

        return existing_content.rstrip() + f"\n\n## Known Users\n- {actor_name}\n"

    def _build_fallback_metadata(self, unified_actor: Dict[str, Any]) -> ExtractedMetadata:
        """Deterministic metadata when LLM extraction fails."""
        description = (
            unified_actor.get("descriptions", {}).get("mitre")
            or unified_actor.get("descriptions", {}).get("etda")
            or "No description available."
        )
        summary = description.split(".")[0].strip()
        if not summary:
            summary = f"Threat actor profile for {unified_actor.get('primary_name', 'unknown actor')}"

        tags = []
        sources = unified_actor.get("sources_present", [])
        if "MITRE" in sources:
            tags.append("known-group")
        if "ETDA" in sources:
            tags.append("profiled")

        return ExtractedMetadata(
            summary_one_liner=summary[:120],
            overview_paragraph=description[:600],
            key_capabilities=[],
            sophistication_level=3,
            sophistication_reasoning="Defaulted due to unavailable/invalid LLM metadata output.",
            attribution_confidence="medium",
            attribution_reasoning="Defaulted due to unavailable/invalid LLM metadata output.",
            tags=tags or ["unknown"],
            tactic_summary={
                "Initial Access": [],
                "Credential Access": [],
                "Lateral Movement": [],
                "Impact": [],
                "Other": [],
            },
            data_gaps=["Metadata extraction fallback used due to LLM timeout or invalid JSON."],
        )
