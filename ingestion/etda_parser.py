"""
Parser for APT ETDA threat_actor_profiles.json (data/threat_actor_profiles.json).
Extracts actor data with exact field names matching the real data structure.
"""

import json
from pathlib import Path
from typing import List, Dict, Any, Optional

import config


class ETDAParser:
    """Parse APT ETDA threat actor profiles JSON file."""

    def __init__(self, json_path: str = f"{config.DATA_DIR}/threat_actor_profiles.json"):
        self.json_path = json_path

    def load_actors(self) -> List[Dict[str, Any]]:
        """Load and parse ETDA actors from JSON file."""
        if not Path(self.json_path).exists():
            return []

        with open(self.json_path, encoding="utf-8-sig", errors="replace") as f:
            data = json.load(f)

        if not isinstance(data, list):
            return []

        actors = []
        for item in data:
            actor = self._parse_actor(item)
            if actor:
                actors.append(actor)

        return actors

    def _parse_actor(self, item: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Parse a single actor entry from ETDA JSON.
        All field names match the real data exactly.
        """
        # Skip invalid entries
        if not item.get("actor"):
            return None

        actor = {
            "actor": item.get("actor"),  # Primary actor name
            "uuid": item.get("uuid"),
            "names": self._parse_names(item.get("names", [])),
            "country": item.get("country", ["[Unknown]"]),  # Array
            "description": item.get("description", ""),
            "motivation": item.get("motivation"),  # Optional array
            "first-seen": item.get("first-seen"),  # Optional string, e.g., "2018"
            "observed-sectors": item.get("observed-sectors", []),  # Optional array
            "observed-countries": item.get("observed-countries", []),  # Optional array
            "tools": item.get("tools", []),  # Optional array of tool name strings
            "operations": self._parse_operations(item.get("operations", [])),  # Optional array
            "information": item.get("information", []),  # Array of URLs
            "last-card-change": item.get("last-card-change"),
        }

        return actor

    def _parse_names(self, names_list: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """
        Parse names array.
        Expected fields: name, name-giver
        """
        parsed = []
        for item in names_list:
            if not item.get("name"):
                continue

            name_entry = {
                "name": item.get("name"),
                "name-giver": item.get("name-giver", ""),
            }
            parsed.append(name_entry)

        return parsed

    def _parse_operations(self, operations_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Parse operations array.
        Expected fields: date, activity (may contain embedded URLs)
        """
        parsed = []
        for item in operations_list:
            if not item.get("activity"):
                continue

            operation = {
                "date": item.get("date", ""),  # e.g., "2018-12", "2020-04"
                "activity": item.get("activity", ""),  # Text and URLs combined
            }
            parsed.append(operation)

        return parsed

    def get_actor_by_name(self, actor_name: str) -> Optional[Dict[str, Any]]:
        """Find a single actor by actor field (case-insensitive)."""
        actors = self.load_actors()
        actor_name_lower = actor_name.lower()
        for actor in actors:
            if actor["actor"].lower() == actor_name_lower:
                return actor
        return None

    def get_all_actor_names(self) -> List[str]:
        """Get all actor names (primary field)."""
        actors = self.load_actors()
        return [actor["actor"] for actor in actors]

    def search_by_alias(self, alias: str) -> Optional[Dict[str, Any]]:
        """Search for actor by any known alias (case-insensitive)."""
        actors = self.load_actors()
        alias_lower = alias.lower()
        
        for actor in actors:
            # Check primary actor name
            if actor["actor"].lower() == alias_lower:
                return actor
            
            # Check all aliases in names[]
            for name_entry in actor.get("names", []):
                if name_entry.get("name", "").lower() == alias_lower:
                    return actor

        return None
