"""
Atomic file writer for wiki pages with backup to .history.
"""

import logging
import shutil
from datetime import datetime
from pathlib import Path

import config


logger = logging.getLogger(__name__)


class FileWriter:
    """Write wiki files atomically with backups."""

    def __init__(self):
        self.wiki_dir = Path(config.WIKI_DIR)

    def write_actor_article(self, actor_name: str, content: str) -> Path:
        """
        Write actor article to threatwiki_data/actors/{actor_name}.md
        Backup existing to .history/ before overwriting.
        
        Args:
            actor_name: Name of actor (will be sanitized)
            content: Markdown content
            
        Returns:
            Path to written file
        """
        safe_name = self._sanitize_filename(actor_name)
        article_dir = self.wiki_dir / "actors"
        article_dir.mkdir(parents=True, exist_ok=True)

        article_path = article_dir / f"{safe_name}.md"
        tmp_path = article_path.parent / f"{safe_name}.md.tmp"

        # Backup existing file
        if article_path.exists():
            self._backup_file(article_path, article_dir / ".history")

        # Atomic write
        try:
            with open(tmp_path, "w", encoding="utf-8") as f:
                f.write(content)
            tmp_path.replace(article_path)
            logger.info(f"Wrote actor article: {article_path}")
            return article_path
        except Exception as e:
            logger.error(f"Failed to write actor article: {e}")
            if tmp_path.exists():
                tmp_path.unlink()
            raise

    def write_technique_page(self, technique_id: str, content: str) -> Path:
        """
        Write technique page to threatwiki_data/techniques/{technique_id}.md
        
        Args:
            technique_id: MITRE technique ID (e.g., "T1003")
            content: Markdown content
            
        Returns:
            Path to written file
        """
        tech_dir = self.wiki_dir / "techniques"
        tech_dir.mkdir(parents=True, exist_ok=True)

        tech_path = tech_dir / f"{technique_id}.md"
        tmp_path = tech_path.parent / f"{technique_id}.md.tmp"

        try:
            with open(tmp_path, "w", encoding="utf-8") as f:
                f.write(content)
            tmp_path.replace(tech_path)
            logger.info(f"Wrote technique page: {tech_path}")
            return tech_path
        except Exception as e:
            logger.error(f"Failed to write technique page: {e}")
            if tmp_path.exists():
                tmp_path.unlink()
            raise

    def write_tool_page(self, tool_name: str, content: str) -> Path:
        """
        Write tool/malware page to threatwiki_data/tools/{tool_name}.md
        
        Args:
            tool_name: Name of tool or malware
            content: Markdown content
            
        Returns:
            Path to written file
        """
        safe_name = self._sanitize_filename(tool_name)
        tools_dir = self.wiki_dir / "tools"
        tools_dir.mkdir(parents=True, exist_ok=True)

        tool_path = tools_dir / f"{safe_name}.md"
        tmp_path = tool_path.parent / f"{safe_name}.md.tmp"

        try:
            with open(tmp_path, "w", encoding="utf-8") as f:
                f.write(content)
            tmp_path.replace(tool_path)
            logger.info(f"Wrote tool page: {tool_path}")
            return tool_path
        except Exception as e:
            logger.error(f"Failed to write tool page: {e}")
            if tmp_path.exists():
                tmp_path.unlink()
            raise

    def write_conflict_report(self, actor_id: str, content: str) -> Path:
        """
        Write contradiction report to threatwiki_data/flags/{actor_id}_conflict.md
        
        Args:
            actor_id: Group ID or ETDA-{uuid}
            content: Markdown content
            
        Returns:
            Path to written file
        """
        flags_dir = self.wiki_dir / "flags"
        flags_dir.mkdir(parents=True, exist_ok=True)

        conflict_path = flags_dir / f"{actor_id}_conflict.md"
        tmp_path = conflict_path.parent / f"{actor_id}_conflict.md.tmp"

        try:
            with open(tmp_path, "w", encoding="utf-8") as f:
                f.write(content)
            tmp_path.replace(conflict_path)
            logger.info(f"Wrote conflict report: {conflict_path}")
            return conflict_path
        except Exception as e:
            logger.error(f"Failed to write conflict report: {e}")
            if tmp_path.exists():
                tmp_path.unlink()
            raise

    def append_to_log(self, entry: str) -> None:
        """
        Append entry to threatwiki_data/log.md
        
        Args:
            entry: Text to append
        """
        log_path = self.wiki_dir / "log.md"
        log_path.parent.mkdir(parents=True, exist_ok=True)

        # Initialize log if it doesn't exist
        if not log_path.exists():
            with open(log_path, "w", encoding="utf-8") as f:
                f.write("# ThreatWiki Ingestion Log\n\n")

        try:
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(entry + "\n")
            logger.info("Appended to ingestion log")
        except Exception as e:
            logger.error(f"Failed to append to log: {e}")
            raise

    def update_index(self, index_rows: list) -> Path:
        """
        Update threatwiki_data/index.md with actor table.
        
        Args:
            index_rows: List of dicts with actor info
                        (each should have: group_id, name, country, motivation, tags, summary)
            
        Returns:
            Path to index.md
        """
        index_path = self.wiki_dir / "index.md"
        tmp_path = index_path.parent / "index.md.tmp"

        # Build markdown table
        lines = [
            "# ThreatWiki Index\n",
            "| Group ID | Name | Country | Motivation | Tags | Summary | Updated |\n",
            "|----------|------|---------|------------|------|---------|----------|\n",
        ]

        for row in sorted(index_rows, key=lambda x: x.get("name", "")):
            group_id = row.get("group_id", "N/A")
            name = row.get("name", "")
            country = row.get("country", "Unknown")
            motivation = row.get("motivation", "—")
            tags = " ".join(row.get("tags", []))
            summary = row.get("summary", "")[:60]
            updated = row.get("updated", "")

            line = f"| {group_id} | {name} | {country} | {motivation} | {tags} | {summary} | {updated} |\n"
            lines.append(line)

        content = "".join(lines)

        try:
            with open(tmp_path, "w", encoding="utf-8") as f:
                f.write(content)
            tmp_path.replace(index_path)
            logger.info(f"Wrote index: {index_path}")
            return index_path
        except Exception as e:
            logger.error(f"Failed to write index: {e}")
            if tmp_path.exists():
                tmp_path.unlink()
            raise

    @staticmethod
    def _sanitize_filename(name: str) -> str:
        """
        Sanitize string for use as filename.
        Replace spaces and special chars with underscores.
        """
        import re
        sanitized = re.sub(r"[^a-zA-Z0-9_-]", "_", name)
        return sanitized

    @staticmethod
    def _backup_file(src_path: Path, backup_dir: Path) -> Path:
        """
        Backup file to .history/ directory with timestamp.
        
        Args:
            src_path: File to backup
            backup_dir: Directory to store backup
            
        Returns:
            Path to backup file
        """
        backup_dir.mkdir(parents=True, exist_ok=True)

        # Create timestamped backup filename
        timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%S")
        backup_name = f"{src_path.stem}_{timestamp}{src_path.suffix}"
        backup_path = backup_dir / backup_name

        try:
            shutil.copy2(src_path, backup_path)
            logger.info(f"Backed up file: {backup_path}")
            return backup_path
        except Exception as e:
            logger.error(f"Failed to backup file: {e}")
            raise
