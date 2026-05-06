"""
Updater: update technique and tool pages with actor information.
"""

import logging
from pathlib import Path
from typing import Dict, Any, Optional

from wiki.file_writer import FileWriter
from llm.extractor import Extractor
import config


logger = logging.getLogger(__name__)


class Updater:
    """Update cross-reference pages (techniques, tools)."""

    def __init__(self, file_writer: FileWriter = None, extractor: Extractor = None):
        self.file_writer = file_writer or FileWriter()
        self.extractor = extractor or Extractor()
        self.wiki_dir = Path(config.WIKI_DIR)

    def update_technique_pages(self, actor_name: str, group_id: Optional[str],
                              techniques: list) -> None:
        """
        Update technique pages to add known user (this actor).
        
        Args:
            actor_name: Name of actor
            group_id: MITRE group ID (for citation)
            techniques: List of technique dicts from unified actor
                       Each has: id, name, description, tactic, sub_techniques
        """
        for tech in techniques:
            technique_id = tech.get("id")
            if not technique_id:
                continue

            tech_path = self.wiki_dir / "techniques" / f"{technique_id}.md"

            # Get or create existing content
            if tech_path.exists():
                with open(tech_path, encoding="utf-8") as f:
                    existing_content = f.read()
            else:
                # Create stub
                existing_content = self._create_technique_stub(
                    technique_id,
                    tech.get("name", technique_id),
                    tech.get("description", ""),
                    tech.get("tactic", ""),
                )

            # Update technique page using LLM
            try:
                updated_content = self.extractor.update_technique_page(
                    existing_content,
                    actor_name,
                    group_id,
                    tech.get("description", "")[:200],
                )

                self.file_writer.write_technique_page(technique_id, updated_content)
                logger.info(f"Updated technique {technique_id} with actor {actor_name}")

            except Exception as e:
                logger.error(f"Failed to update technique {technique_id}: {e}")

    def update_tool_pages(self, actor_name: str, tools: list, tool_type: str = "tool") -> None:
        """
        Update tool/malware pages to add known user.
        Simple append to "Known Users" section (no LLM needed).
        
        Args:
            actor_name: Name of actor
            tools: List of tool dicts (id, name, description)
            tool_type: "tool" or "malware"
        """
        for tool in tools:
            tool_name = tool.get("name")
            if not tool_name:
                continue

            safe_name = FileWriter._sanitize_filename(tool_name)
            tool_path = self.wiki_dir / "tools" / f"{safe_name}.md"

            # Get or create existing content
            if tool_path.exists():
                with open(tool_path, encoding="utf-8") as f:
                    existing_content = f.read()
            else:
                # Create stub
                existing_content = self._create_tool_stub(
                    tool_name,
                    tool_type,
                    tool.get("description", ""),
                )

            # Append to Known Users section if not already there
            updated_content = self._append_to_known_users(
                existing_content,
                actor_name,
                existing_content
            )

            if updated_content != existing_content:
                self.file_writer.write_tool_page(tool_name, updated_content)
                logger.info(f"Updated tool {tool_name} with actor {actor_name}")

    def _create_technique_stub(self, technique_id: str, name: str,
                              description: str, tactic: str) -> str:
        """Create a stub technique page."""
        return f"""# {technique_id} — {name}

**Tactic:** {tactic or "Unknown"}

## Description
{description or "No description available."}

## Known Users
This technique has been observed in use by the following threat actors:

"""

    def _create_tool_stub(self, tool_name: str, tool_type: str, description: str) -> str:
        """Create a stub tool/malware page."""
        type_label = "Tool" if tool_type == "tool" else "Malware"
        return f"""# {tool_name}

**Type:** {type_label}

## Description
{description or "No description available."}

## Known Users
This {tool_type.lower()} has been observed in use by the following threat actors:

"""

    def _append_to_known_users(self, content: str, actor_name: str,
                               reference_section: str = "") -> str:
        """
        Append actor to "Known Users" section if not already present.
        
        Args:
            content: Current page content
            actor_name: Actor to append
            reference_section: (unused, kept for compatibility)
            
        Returns:
            Updated content (or original if actor already listed)
        """
        # Check if actor already listed
        if f"- {actor_name}" in content or f"- **{actor_name}" in content:
            return content

        # Find "Known Users" section
        lines = content.split("\n")
        known_users_idx = None

        for i, line in enumerate(lines):
            if "known users" in line.lower():
                known_users_idx = i
                break

        if known_users_idx is None:
            # Section doesn't exist, append it
            return content + f"\n\n## Known Users\n- {actor_name}\n"

        # Insert actor after the section header (and any introductory text)
        # Find where to insert (after first non-header content line)
        insert_idx = known_users_idx + 1

        # Skip past any descriptive text that's not a list item
        while insert_idx < len(lines):
            line = lines[insert_idx].strip()
            if line.startswith("-") or line.startswith("*"):
                break
            if not line or line.startswith("#"):
                insert_idx += 1
            else:
                insert_idx += 1
                break

        # Insert the new actor
        lines.insert(insert_idx, f"- {actor_name}")
        return "\n".join(lines)
