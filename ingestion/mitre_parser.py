"""
Parser for MITRE ATT&CK groups JSON (data/mitre_attack_groups.json).
Extracts group data with exact field names matching the real data structure.
"""

import json
from pathlib import Path
from typing import List, Dict, Any, Optional

import config


class MitreParser:
    """Parse MITRE ATT&CK groups JSON file."""

    def __init__(self, json_path: str = f"{config.DATA_DIR}/mitre_attack_groups.json"):
        self.json_path = json_path

    def load_groups(self) -> List[Dict[str, Any]]:
        """Load and parse MITRE groups from JSON file."""
        if not Path(self.json_path).exists():
            return []

        with open(self.json_path, encoding="utf-8-sig", errors="replace") as f:
            data = json.load(f)

        if not isinstance(data, list):
            return []

        groups = []
        for item in data:
            group = self._parse_group(item)
            if group:
                groups.append(group)

        return groups

    def _parse_group(self, item: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Parse a single group entry from MITRE JSON.
        Extract only essential fields; ignore MongoDB _id.
        """
        # Skip invalid entries
        if not item.get("group_id"):
            return None

        group = {
            "group_id": item.get("group_id"),  # e.g., "G0119"
            "group_name": item.get("group_name"),  # Primary name
            "stix_id": item.get("stix_id"),
            "description": item.get("description", ""),
            "created": item.get("created"),  # ISO timestamp
            "modified": item.get("modified"),  # ISO timestamp
            "associated_groups": item.get("associated_groups", []),  # List of aliases
            "software_used": self._parse_software(item.get("software_used", [])),
            "techniques_used": self._parse_techniques(item.get("techniques_used", [])),
            "references": self._parse_references(item.get("references", [])),
        }

        return group

    def _parse_software(self, software_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Parse software_used array.
        Expected fields: id, name, type (tool/malware), description
        """
        parsed = []
        for item in software_list:
            if not item.get("name"):
                continue

            software = {
                "id": item.get("id"),  # e.g., "S0002"
                "name": item.get("name"),
                "type": item.get("type", "tool"),  # "tool" or "malware"
                "description": item.get("description", ""),
            }
            parsed.append(software)

        return parsed

    def _parse_techniques(self, techniques_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Parse techniques_used array.
        Expected fields: technique_id, name, description, sub_techniques
        """
        parsed = []
        for item in techniques_list:
            if not item.get("technique_id"):
                continue

            technique = {
                "technique_id": item.get("technique_id"),  # e.g., "T1003"
                "name": item.get("name"),
                "description": item.get("description", ""),
                "sub_techniques": self._parse_sub_techniques(
                    item.get("sub_techniques", [])
                ),
            }
            parsed.append(technique)

        return parsed

    def _parse_sub_techniques(self, sub_techniques_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Parse sub_techniques array.
        Expected fields: id, name, description, stix_id
        """
        parsed = []
        for item in sub_techniques_list:
            if not item.get("id"):
                continue

            sub_technique = {
                "id": item.get("id"),  # e.g., "T1003.001"
                "name": item.get("name"),
                "description": item.get("description", ""),
                "stix_id": item.get("stix_id"),
            }
            parsed.append(sub_technique)

        return parsed

    def _parse_references(self, references_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Parse references array.
        Filter to only include entries with URLs (skip aliases).
        Expected fields: source, url, description
        """
        parsed = []
        for item in references_list:
            # Skip entries without URL (these are alias cross-refs)
            if not item.get("url"):
                continue

            reference = {
                "source": item.get("source", ""),
                "url": item.get("url"),
                "description": item.get("description", ""),
            }
            parsed.append(reference)

        return parsed

    def get_group_by_id(self, group_id: str) -> Optional[Dict[str, Any]]:
        """Find a single group by group_id."""
        groups = self.load_groups()
        for group in groups:
            if group["group_id"] == group_id:
                return group
        return None

    def get_all_group_ids(self) -> List[str]:
        """Get all group IDs."""
        groups = self.load_groups()
        return [group["group_id"] for group in groups]
