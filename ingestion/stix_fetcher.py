"""
Fetcher for MITRE STIX data (enterprise, ics, mobile ATT&CK frameworks).
Downloads and caches STIX JSON with 24-hour TTL.
Extracts intrusion-sets (groups), attack-patterns (techniques), and relationships.
"""

import json
import time
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta

import requests

import config


class StixFetcher:
    """Fetch and cache STIX data from MITRE CTI."""

    def __init__(self):
        self.cache_dir = Path(config.DATA_DIR) / "stix_cache"
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.ttl_seconds = config.STIX_CACHE_TTL_SECS  # 24 hours

    def fetch_all(self, force: bool = False) -> Dict[str, Any]:
        """
        Fetch all STIX sources (enterprise, ics, mobile).
        Returns combined data: intrusion_sets, attack_patterns, relationships.
        """
        result = {
            "intrusion_sets": {},  # indexed by STIX ID
            "attack_patterns": {},  # indexed by STIX ID
            "relationships": [],  # raw relationship objects
            "timestamp": datetime.utcnow().isoformat(),
        }

        for framework_name, url in config.STIX_SOURCES.items():
            stix_data = self.fetch_framework(framework_name, url, force=force)
            
            # Merge intrusion sets
            for stix_id, obj in stix_data.get("intrusion_sets", {}).items():
                if stix_id not in result["intrusion_sets"]:
                    result["intrusion_sets"][stix_id] = obj

            # Merge attack patterns
            for stix_id, obj in stix_data.get("attack_patterns", {}).items():
                if stix_id not in result["attack_patterns"]:
                    result["attack_patterns"][stix_id] = obj

            # Append relationships
            result["relationships"].extend(stix_data.get("relationships", []))

        return result

    def fetch_framework(self, framework_name: str, url: str, 
                       force: bool = False) -> Dict[str, Any]:
        """
        Fetch a single STIX framework (enterprise, ics, or mobile).
        Returns extracted intrusion_sets, attack_patterns, relationships.
        """
        cache_file = self.cache_dir / f"{framework_name}-attack.json"

        # Check cache validity
        if cache_file.exists() and not force:
            mtime = cache_file.stat().st_mtime
            age_seconds = time.time() - mtime
            if age_seconds < self.ttl_seconds:
                return self._load_cache(cache_file)

        # Fetch from network
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            stix_data = response.json()
        except Exception as e:
            print(f"Warning: Failed to fetch {framework_name} STIX: {e}")
            # Fall back to cache if available
            if cache_file.exists():
                return self._load_cache(cache_file)
            return {
                "intrusion_sets": {},
                "attack_patterns": {},
                "relationships": [],
            }

        # Parse STIX data
        result = self._parse_stix(stix_data)

        # Cache it
        with open(cache_file, "w") as f:
            json.dump(result, f, indent=2)

        return result

    def _parse_stix(self, stix_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract intrusion-sets, attack-patterns, and relationships from STIX.
        """
        result = {
            "intrusion_sets": {},
            "attack_patterns": {},
            "relationships": [],
        }

        objects = stix_data.get("objects", [])

        for obj in objects:
            obj_type = obj.get("type")

            if obj_type == "intrusion-set":
                result["intrusion_sets"][obj["id"]] = self._parse_intrusion_set(obj)

            elif obj_type == "attack-pattern":
                result["attack_patterns"][obj["id"]] = self._parse_attack_pattern(obj)

            elif obj_type == "relationship":
                result["relationships"].append(obj)

        return result

    def _parse_intrusion_set(self, obj: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse an intrusion-set object.
        Extract: name, aliases, external_references, description
        """
        parsed = {
            "stix_id": obj.get("id"),
            "name": obj.get("name"),
            "aliases": obj.get("aliases", []),
            "description": obj.get("description", ""),
            "external_references": obj.get("external_references", []),
        }
        return parsed

    def _parse_attack_pattern(self, obj: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse an attack-pattern object.
        Extract: name, description, kill_chain_phases (for tactic name)
        """
        kill_chain = obj.get("kill_chain_phases", [])
        
        # Extract tactic from kill_chain_phases
        tactics = []
        for kc in kill_chain:
            phase_name = kc.get("phase_name", "")
            if phase_name:
                # Normalize phase name (e.g., "credential-access" → "Credential Access")
                tactic = self._normalize_tactic(phase_name)
                if tactic:
                    tactics.append(tactic)

        parsed = {
            "stix_id": obj.get("id"),
            "name": obj.get("name"),
            "description": obj.get("description", ""),
            "tactics": tactics,
            "external_references": obj.get("external_references", []),
        }
        return parsed

    def _normalize_tactic(self, phase_name: str) -> Optional[str]:
        """
        Normalize kill_chain_phases phase_name to human-readable tactic.
        E.g., "credential-access" → "Credential Access"
        """
        # Map of STIX phase names to proper tactic names
        tactic_map = {
            "reconnaissance": "Reconnaissance",
            "resource-development": "Resource Development",
            "initial-access": "Initial Access",
            "execution": "Execution",
            "persistence": "Persistence",
            "privilege-escalation": "Privilege Escalation",
            "defense-evasion": "Defense Evasion",
            "credential-access": "Credential Access",
            "discovery": "Discovery",
            "lateral-movement": "Lateral Movement",
            "collection": "Collection",
            "command-and-control": "Command and Control",
            "exfiltration": "Exfiltration",
            "impact": "Impact",
        }
        return tactic_map.get(phase_name.lower())

    def _load_cache(self, cache_file: Path) -> Dict[str, Any]:
        """Load cached STIX data."""
        try:
            with open(cache_file, encoding="utf-8-sig", errors="replace") as f:
                return json.load(f)
        except Exception:
            return {
                "intrusion_sets": {},
                "attack_patterns": {},
                "relationships": [],
            }

    def get_intrusion_set_by_name(self, name: str, stix_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Find an intrusion-set by name (case-insensitive)."""
        name_lower = name.lower()
        for stix_id, obj in stix_data.get("intrusion_sets", {}).items():
            if obj.get("name", "").lower() == name_lower:
                return obj
            # Check aliases
            for alias in obj.get("aliases", []):
                if alias.lower() == name_lower:
                    return obj
        return None

    def get_attack_pattern_by_id(self, pattern_id: str, 
                                 stix_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Find an attack-pattern by STIX ID."""
        intrusion_sets = stix_data.get("attack_patterns", {})
        return intrusion_sets.get(pattern_id)
