"""
SQLite database CRUD operations for ThreatWiki.
"""

import sqlite3
import json
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any

import config


class Database:
    def __init__(self, db_path: str = config.DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        """Initialize database with schema."""
        with sqlite3.connect(self.db_path) as conn:
            schema_path = Path(__file__).parent / "schema.sql"
            with open(schema_path) as f:
                conn.executescript(f.read())
            conn.commit()

    def _get_conn(self) -> sqlite3.Connection:
        """Get a database connection."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    # ─── Actors ────────────────────────────────────

    def upsert_actor(self, actor: Dict[str, Any]) -> None:
        """Insert or update an actor record."""
        conn = self._get_conn()
        try:
            actor["updated_at"] = datetime.utcnow().isoformat()
            
            # Convert JSON fields
            actor["aliases"] = json.dumps(actor.get("aliases", []))
            actor["country"] = json.dumps(actor.get("country", []))
            actor["motivation"] = json.dumps(actor.get("motivation", []))
            actor["target_sectors"] = json.dumps(actor.get("target_sectors", []))
            actor["target_countries"] = json.dumps(actor.get("target_countries", []))
            actor["tags"] = json.dumps(actor.get("tags", []))
            actor["sources_present"] = json.dumps(actor.get("sources_present", []))
            actor["data_gaps"] = json.dumps(actor.get("data_gaps", []))

            placeholders = ", ".join([f":{k}" for k in actor.keys()])
            columns = ", ".join(actor.keys())
            update_clause = ", ".join([f"{k} = :{k}" for k in actor.keys() if k != "id"])

            query = f"""
                INSERT INTO actors ({columns})
                VALUES ({placeholders})
                ON CONFLICT(id) DO UPDATE SET {update_clause}
            """

            conn.execute(query, actor)
            conn.commit()
        finally:
            conn.close()

    def get_actor(self, actor_id: str) -> Optional[Dict[str, Any]]:
        """Get actor by ID."""
        conn = self._get_conn()
        try:
            row = conn.execute(
                "SELECT * FROM actors WHERE id = ?", (actor_id,)
            ).fetchone()
            if not row:
                return None

            # Parse JSON fields
            actor = dict(row)
            for key in ["aliases", "country", "motivation", "target_sectors", 
                       "target_countries", "tags", "sources_present", "data_gaps"]:
                if actor.get(key):
                    actor[key] = json.loads(actor[key])
            
            return actor
        finally:
            conn.close()

    def get_all_actors(self, limit: int = 1000, offset: int = 0) -> List[Dict[str, Any]]:
        """Get all actors with pagination."""
        conn = self._get_conn()
        try:
            rows = conn.execute(
                "SELECT * FROM actors ORDER BY updated_at DESC LIMIT ? OFFSET ?",
                (limit, offset)
            ).fetchall()
            
            actors = []
            for row in rows:
                actor = dict(row)
                for key in ["aliases", "country", "motivation", "target_sectors",
                           "target_countries", "tags", "sources_present", "data_gaps"]:
                    if actor.get(key):
                        actor[key] = json.loads(actor[key])
                actors.append(actor)
            
            return actors
        finally:
            conn.close()

    def count_actors(self) -> int:
        """Count total actors."""
        conn = self._get_conn()
        try:
            count = conn.execute("SELECT COUNT(*) FROM actors").fetchone()[0]
            return count
        finally:
            conn.close()

    # ─── Techniques ────────────────────────────────

    def upsert_technique(self, technique_id: str, name: str, tactic: str, 
                        description: str, article_path: Optional[str] = None) -> None:
        """Insert or update a technique."""
        conn = self._get_conn()
        try:
            conn.execute(
                """INSERT INTO techniques (id, name, tactic, description, article_path, updated_at)
                   VALUES (?, ?, ?, ?, ?, ?)
                   ON CONFLICT(id) DO UPDATE SET name = ?, tactic = ?, description = ?, 
                   article_path = ?, updated_at = ?""",
                (technique_id, name, tactic, description, article_path, datetime.utcnow().isoformat(),
                 name, tactic, description, article_path, datetime.utcnow().isoformat())
            )
            conn.commit()
        finally:
            conn.close()

    def get_technique(self, technique_id: str) -> Optional[Dict[str, Any]]:
        """Get technique by ID."""
        conn = self._get_conn()
        try:
            row = conn.execute(
                "SELECT * FROM techniques WHERE id = ?", (technique_id,)
            ).fetchone()
            return dict(row) if row else None
        finally:
            conn.close()

    def get_all_techniques(self) -> List[Dict[str, Any]]:
        """Get all techniques."""
        conn = self._get_conn()
        try:
            rows = conn.execute("SELECT * FROM techniques ORDER BY id").fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()

    # ─── Software ──────────────────────────────────

    def upsert_software(self, software_id: str, name: str, software_type: str,
                       description: str, article_path: Optional[str] = None) -> None:
        """Insert or update a software/tool/malware record."""
        conn = self._get_conn()
        try:
            conn.execute(
                """INSERT INTO software (id, name, type, description, article_path)
                   VALUES (?, ?, ?, ?, ?)
                   ON CONFLICT(id) DO UPDATE SET name = ?, type = ?, description = ?, article_path = ?""",
                (software_id, name, software_type, description, article_path,
                 name, software_type, description, article_path)
            )
            conn.commit()
        finally:
            conn.close()

    def get_software(self, software_id: str) -> Optional[Dict[str, Any]]:
        """Get software by ID."""
        conn = self._get_conn()
        try:
            row = conn.execute(
                "SELECT * FROM software WHERE id = ?", (software_id,)
            ).fetchone()
            return dict(row) if row else None
        finally:
            conn.close()

    # ─── Actor-Technique Relationships ─────────────

    def add_actor_technique(self, actor_id: str, technique_id: str, 
                           sub_technique_id: Optional[str] = None) -> None:
        """Link a technique to an actor."""
        conn = self._get_conn()
        try:
            conn.execute(
                """INSERT OR IGNORE INTO actor_techniques (actor_id, technique_id, sub_technique_id)
                   VALUES (?, ?, ?)""",
                (actor_id, technique_id, sub_technique_id)
            )
            conn.commit()
        finally:
            conn.close()

    def get_actor_techniques(self, actor_id: str) -> List[Dict[str, Any]]:
        """Get all techniques used by an actor."""
        conn = self._get_conn()
        try:
            rows = conn.execute(
                """SELECT t.* FROM techniques t
                   JOIN actor_techniques at ON t.id = at.technique_id
                   WHERE at.actor_id = ?
                   ORDER BY t.id""",
                (actor_id,)
            ).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()

    # ─── Contradictions ────────────────────────────

    def add_contradiction(self, actor_id: str, field: str, mitre_value: str,
                         etda_value: str, severity: str, explanation: str) -> None:
        """Record a data contradiction."""
        conn = self._get_conn()
        try:
            conn.execute(
                """INSERT INTO contradictions (actor_id, field, mitre_value, etda_value, severity, explanation)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (actor_id, field, mitre_value, etda_value, severity, explanation)
            )
            conn.commit()
        finally:
            conn.close()

    def get_contradictions(self, actor_id: Optional[str] = None, 
                          resolved: bool = False) -> List[Dict[str, Any]]:
        """Get contradictions, optionally filtered by actor or resolution status."""
        conn = self._get_conn()
        try:
            if actor_id:
                rows = conn.execute(
                    "SELECT * FROM contradictions WHERE actor_id = ? AND resolved = ? ORDER BY created_at DESC",
                    (actor_id, resolved)
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM contradictions WHERE resolved = ? ORDER BY created_at DESC",
                    (resolved,)
                ).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()

    def resolve_contradiction(self, contradiction_id: int) -> None:
        """Mark a contradiction as resolved."""
        conn = self._get_conn()
        try:
            conn.execute(
                "UPDATE contradictions SET resolved = TRUE WHERE id = ?",
                (contradiction_id,)
            )
            conn.commit()
        finally:
            conn.close()

    # ─── Ingestion Log ─────────────────────────────

    def log_ingestion(self, actor_id: str, action: str, sources_used: List[str],
                     model_used: str, duration_seconds: float, 
                     techniques_count: int, contradictions_count: int) -> None:
        """Log an ingestion action."""
        conn = self._get_conn()
        try:
            conn.execute(
                """INSERT INTO ingestion_log 
                   (actor_id, action, sources_used, model_used, duration_seconds, 
                    techniques_count, contradictions_count)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (actor_id, action, json.dumps(sources_used), model_used, 
                 duration_seconds, techniques_count, contradictions_count)
            )
            conn.commit()
        finally:
            conn.close()

    def get_ingestion_log(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        """Get ingestion log with pagination."""
        conn = self._get_conn()
        try:
            rows = conn.execute(
                "SELECT * FROM ingestion_log ORDER BY created_at DESC LIMIT ? OFFSET ?",
                (limit, offset)
            ).fetchall()
            
            log_entries = []
            for row in rows:
                entry = dict(row)
                entry["sources_used"] = json.loads(entry.get("sources_used", "[]"))
                log_entries.append(entry)
            
            return log_entries
        finally:
            conn.close()

    # ─── Full-Text Search ──────────────────────────

    def update_fts_index(self, actor_id: str, primary_name: str, aliases: str,
                        summary: str, tags: str) -> None:
        """Update FTS index for an actor."""
        conn = self._get_conn()
        try:
            conn.execute(
                """INSERT INTO actors_fts (id, primary_name, aliases, summary, tags)
                   VALUES (?, ?, ?, ?, ?)
                   ON CONFLICT(id) DO UPDATE SET primary_name = ?, aliases = ?, summary = ?, tags = ?""",
                (actor_id, primary_name, aliases, summary, tags,
                 primary_name, aliases, summary, tags)
            )
            conn.commit()
        finally:
            conn.close()

    def search_actors(self, query: str, limit: int = 50) -> List[Dict[str, Any]]:
        """Full-text search for actors."""
        conn = self._get_conn()
        try:
            rows = conn.execute(
                """SELECT * FROM actors_fts WHERE actors_fts MATCH ? 
                   ORDER BY rank LIMIT ?""",
                (query, limit)
            ).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()
