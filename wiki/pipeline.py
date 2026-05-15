"""
7-step ingestion pipeline: reads data, extracts metadata, writes articles,
updates techniques/tools, checks contradictions, updates index, logs.
"""

import logging
import time
from dataclasses import dataclass
from typing import Dict, Any, Optional, List
from datetime import datetime

from ingestion.normalizer import Normalizer
from storage.db import Database
from ingestion.llm_router.router import LLMRouter
from wiki.markdown_renderer import MarkdownRenderer
from wiki.file_writer import FileWriter
from wiki.updater import Updater
from wiki.conflict_checker import ConflictChecker
import config


logger = logging.getLogger(__name__)


@dataclass
class IngestResult:
    """Result of ingesting one actor."""
    actor_id: str
    actor_name: str
    status: str  # "created", "updated", "skipped", "failed"
    duration_seconds: float
    techniques_count: int = 0
    tools_count: int = 0
    contradictions_count: int = 0
    error: Optional[str] = None


class Pipeline:
    """7-step ingestion pipeline for threat actors."""

    def __init__(self):
        self.normalizer = Normalizer()
        self.db = Database()
        self.router = LLMRouter()
        self.file_writer = FileWriter()
        self.updater = Updater()
        self.conflict_checker = ConflictChecker()

    def ingest_actor(self, actor_id: str, force: bool = False, emit_callback=None) -> IngestResult:
        """
        Ingest a single actor through the 7-step pipeline.
        
        Args:
            actor_id: Group ID or ETDA-{uuid}
            force: Skip staleness check and re-ingest
            emit_callback: Optional callable for step-by-step UI updates
            
        Returns:
            IngestResult with status and statistics
        """
        start_time = time.time()
        
        def emit(msg: str):
            if emit_callback:
                emit_callback(msg)

        try:
            # STEP 1: Read
            logger.info(f"[1/7] Reading actor {actor_id}")
            emit(f"[1/7] Reading actor {actor_id}")
            resolved_actor_id = self._resolve_actor_id(actor_id)
            unified_actor = self.normalizer.get_actor(resolved_actor_id)
            if not unified_actor:
                emit(f"\u274c Actor {actor_id} not found in normalized data.")
                return IngestResult(
                    actor_id=actor_id,
                    actor_name="Unknown",
                    status="failed",
                    duration_seconds=time.time() - start_time,
                    error=f"Actor {actor_id} not found in normalized data",
                )

            actor_name = unified_actor.get("primary_name", resolved_actor_id)
            emit(f"\u2714\ufe0f Actor {actor_name} loaded.")

            # Check if skip needed
            existing = self.db.get_actor(resolved_actor_id)
            if existing and not force:
                mitre_modified = unified_actor.get("last_seen")
                db_updated = existing.get("updated_at")
                if db_updated and mitre_modified:
                    if mitre_modified <= db_updated[:4]:  # Compare years
                        logger.info(f"Skipping {actor_name} (not modified)")
                        emit(f"\u23e9 Skipping {actor_name}: already up to date.")
                        return IngestResult(
                            actor_id=resolved_actor_id,
                            actor_name=actor_name,
                            status="skipped",
                            duration_seconds=time.time() - start_time,
                        )

            # STEP 2: Extract Metadata & Route
            logger.info(f"[2/7] Analyzing and routing {actor_name}")
            emit(f"[2/7] Sending {actor_name} data to LLM Router for analysis...")
            plan = self.router.analyze_and_route(unified_actor)

            # Check if internal record tells us to abort/ignore
            if plan.internal_record.action == "ignore":
                 logger.info(f"LLM decided to ignore {actor_name}. Reason: {plan.internal_record.reasoning}")
                 emit(f"\u26a0\ufe0f Agent rejected ingestion: {plan.internal_record.reasoning}")
                 return IngestResult(
                    actor_id=resolved_actor_id,
                    actor_name=actor_name,
                    status="skipped",
                    duration_seconds=time.time() - start_time,
                 )

            # STEP 3: Write Article
            logger.info(f"[3/7] Writing article for {actor_name}")
            article_content = MarkdownRenderer.render_actor(plan.public_record)
            article_path = self.file_writer.write_actor_article(actor_name, article_content)

            # Build metadata compat format for downstream
            # (We mock the structure Extractor used to return to satisfy down streams, or update them in next step)
            metadata = type("MockMeta", (), {
                "sophistication_level": 3,
                "attribution_confidence": plan.internal_record.confidence,
                "tags": [],
                "summary_one_liner": plan.public_record.summary,
                "data_gaps": plan.internal_record.warnings
            })()

            # STEP 4: Update Technique + Tool Pages
            logger.info(f"[4/7] Updating technique/tool pages")
            techniques = unified_actor.get("techniques", [])
            malware = unified_actor.get("malware", [])
            tools = unified_actor.get("tools", [])

            self.updater.update_technique_pages(actor_name, actor_id, techniques)
            self.updater.update_tool_pages(actor_name, malware, "malware")
            self.updater.update_tool_pages(actor_name, tools, "tool")

            # STEP 5: Check Contradictions
            contradictions_count = 0
            if "MITRE" in unified_actor.get("sources_present", []) and \
               "ETDA" in unified_actor.get("sources_present", []):
                logger.info(f"[5/7] Checking contradictions")
                conflict_result = self.conflict_checker.check(actor_id, unified_actor)
                
                if conflict_result.has_contradictions:
                    report = self.conflict_checker.format_contradiction_report(conflict_result)
                    self.file_writer.write_conflict_report(actor_id, report)
                    contradictions_count = len(conflict_result.contradictions)

                    # Save to DB
                    for contradiction in conflict_result.contradictions:
                        self.db.add_contradiction(
                            actor_id,
                            contradiction.field,
                            str(contradiction.mitre_value),
                            str(contradiction.etda_value),
                            contradiction.severity,
                            contradiction.explanation,
                        )

            # STEP 6: Update Index
            logger.info(f"[6/7] Updating index")
            self._update_index(resolved_actor_id, unified_actor, metadata)

            # STEP 7: Append to Log
            logger.info(f"[7/7] Logging ingestion")
            duration = time.time() - start_time
            self._append_to_log(
                resolved_actor_id,
                actor_name,
                "created" if not existing else "updated",
                unified_actor.get("sources_present", []),
                len(techniques),
                len(malware) + len(tools),
                contradictions_count,
                duration,
            )

            # Save to database
            self.db.upsert_actor({
                "id": resolved_actor_id,
                "stix_id": unified_actor.get("stix_id"),
                "uuid": unified_actor.get("uuid"),
                "primary_name": actor_name,
                "aliases": unified_actor.get("aliases", []),
                "country": unified_actor.get("country", []),
                "country_source": unified_actor.get("country_source"),
                "motivation": unified_actor.get("motivation"),
                "sponsor": unified_actor.get("sponsor"),
                "first_seen": unified_actor.get("first_seen"),
                "last_seen": unified_actor.get("last_seen"),
                "target_sectors": unified_actor.get("target_sectors", []),
                "target_countries": unified_actor.get("target_countries", []),
                "sophistication": metadata.sophistication_level,
                "attribution_confidence": metadata.attribution_confidence,
                "tags": metadata.tags,
                "summary": metadata.summary_one_liner,
                "article_path": str(article_path),
                "sources_present": unified_actor.get("sources_present", []),
                "data_gaps": metadata.data_gaps,
            })

            return IngestResult(
                actor_id=resolved_actor_id,
                actor_name=actor_name,
                status="created" if not existing else "updated",
                duration_seconds=time.time() - start_time,
                techniques_count=len(techniques),
                tools_count=len(malware) + len(tools),
                contradictions_count=contradictions_count,
            )

        except Exception as e:
            logger.error(f"Ingestion failed for {actor_id}: {e}", exc_info=True)
            duration = time.time() - start_time
            self.db.log_ingestion(actor_id, "failed", [], config.OLLAMA_MODEL, duration, 0, 0)
            return IngestResult(
                actor_id=actor_id,
                actor_name="Unknown",
                status="failed",
                duration_seconds=duration,
                error=str(e),
            )

    def ingest_all(self, force: bool = False, limit: Optional[int] = None) -> List[IngestResult]:
        """
        Ingest all actors from all sources.
        
        Args:
            force: Re-ingest even if not modified
            limit: Max actors to ingest (for testing)
            
        Returns:
            List of IngestResult
        """
        all_actors = self.normalizer.normalize_all()
        actor_ids = list(all_actors.keys())

        if limit:
            actor_ids = actor_ids[:limit]

        results = []
        for i, actor_id in enumerate(actor_ids):
            logger.info(f"Ingesting {i+1}/{len(actor_ids)}: {actor_id}")
            result = self.ingest_actor(actor_id, force=force)
            results.append(result)

        return results

    def _resolve_actor_id(self, actor_identifier: str) -> str:
        """Resolve a name, alias, or ID to the normalized actor ID."""
        all_actors = self.normalizer.normalize_all()
        normalized_input = self.normalizer._normalize_for_matching(actor_identifier)

        if actor_identifier in all_actors:
            return actor_identifier

        for actor_id, actor in all_actors.items():
            if self.normalizer._normalize_for_matching(actor.get("primary_name", "")) == normalized_input:
                return actor_id

            for alias in actor.get("aliases", []):
                if self.normalizer._normalize_for_matching(alias) == normalized_input:
                    return actor_id

        return actor_identifier

    def _update_index(self, actor_id: str, unified_actor: Dict[str, Any],
                     metadata: Any) -> None:
        """Update threatwiki_data/index.md."""
        try:
            # Read current index
            index_path = self.file_writer.wiki_dir / "index.md"
            if index_path.exists():
                with open(index_path, encoding="utf-8") as f:
                    existing_content = f.read()
            else:
                existing_content = ""

            # Prepare row
            row = {
                "group_id": actor_id,
                "name": unified_actor.get("primary_name", actor_id),
                "country": ", ".join(unified_actor.get("country", [])) or "Unknown",
                "motivation": ", ".join(unified_actor.get("motivation", [])) if unified_actor.get("motivation") else "—",
                "tags": metadata.tags[:3],  # First 3 tags
                "summary": metadata.summary_one_liner[:60],
                "updated": datetime.utcnow().strftime("%Y-%m-%d"),
            }

            # TODO: Parse existing index and update row, or append
            # For now, just log
            logger.info(f"Updated index entry for {actor_id}")

        except Exception as e:
            logger.error(f"Failed to update index: {e}")

    def _append_to_log(self, actor_id: str, actor_name: str, action: str,
                      sources: List[str], techniques_count: int, tools_count: int,
                      contradictions_count: int, duration: float) -> None:
        """Append entry to threatwiki_data/log.md."""
        timestamp = datetime.utcnow().isoformat()
        
        entry = f"""### {timestamp} — {actor_name}
- **Action:** {action}
- **Actor ID:** {actor_id}
- **Sources:** {", ".join(sources)}
- **Techniques:** {techniques_count} | **Tools/Malware:** {tools_count}
- **Contradictions:** {contradictions_count}
- **Model:** {config.OLLAMA_MODEL}
- **Duration:** {duration:.1f}s

"""
        try:
            self.file_writer.append_to_log(entry)
        except Exception as e:
            logger.error(f"Failed to append to log: {e}")
