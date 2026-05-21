"""
Normalizer: Merge MITRE, ETDA, and STIX data into unified actor records.
Performs alias matching and produces the normalized output dict per actor.
"""

import re
from typing import Dict, List, Any, Optional
from datetime import datetime

from ingestion.mitre_parser import MitreParser
from ingestion.etda_parser import ETDAParser
from ingestion.stix_fetcher import StixFetcher


class Normalizer:
    """Merge all three data sources into unified actor records."""

    def __init__(self):
        self.mitre_parser = MitreParser()
        self.etda_parser = ETDAParser()
        self.stix_fetcher = StixFetcher()
        self.stix_data = None

    def _load_stix(self):
        """Lazy load STIX data on first access."""
        if self.stix_data is None:
            self.stix_data = self.stix_fetcher.fetch_all()

    def normalize_all(self) -> Dict[str, Dict[str, Any]]:
        """
        Normalize all actors from all sources.
        Returns dict keyed by group_id or "ETDA-{uuid[:8]}"
        """
        self._load_stix()
        result = {}

        mitre_groups = self.mitre_parser.load_groups()
        etda_actors = self.etda_parser.load_actors()

        # Process MITRE groups
        matched_etda = set()
        for mitre_group in mitre_groups:
            actor_id = mitre_group["group_id"]
            etda_match = self._find_etda_match(mitre_group)
            
            if etda_match:
                matched_etda.add(etda_match["uuid"])
                unified = self._merge_sources(mitre_group, etda_match)
            else:
                unified = self._from_mitre_only(mitre_group)

            result[actor_id] = unified

        # Process unmatched ETDA actors
        for etda_actor in etda_actors:
            if etda_actor["uuid"] not in matched_etda:
                actor_id = f"ETDA-{etda_actor['uuid'][:8]}"
                unified = self._from_etda_only(etda_actor)
                result[actor_id] = unified

        return result

    def get_actor(self, actor_id: str) -> Optional[Dict[str, Any]]:
        """Get a single normalized actor by ID."""
        all_actors = self.normalize_all()
        return all_actors.get(actor_id)

    def _normalize_for_matching(self, name: str) -> str:
        """
        Normalize name for alias matching.
        Lowercase, remove spaces and punctuation.
        """
        return re.sub(r"[^a-z0-9]", "", name.lower())

    def _find_etda_match(self, mitre_group: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Find matching ETDA actor for a MITRE group.
        Match by name or aliases, case/punctuation insensitive.
        """
        mitre_names = [mitre_group["group_name"]] + mitre_group.get("associated_groups", [])
        mitre_names_norm = [self._normalize_for_matching(n) for n in mitre_names]

        etda_actors = self.etda_parser.load_actors()

        for etda_actor in etda_actors:
            etda_primary = self._normalize_for_matching(etda_actor["actor"])
            if etda_primary in mitre_names_norm:
                return etda_actor

            # Check aliases
            for name_entry in etda_actor.get("names", []):
                etda_alias = self._normalize_for_matching(name_entry.get("name", ""))
                if etda_alias in mitre_names_norm:
                    return etda_actor

        return None

    def _merge_sources(self, mitre_group: Dict[str, Any], 
                      etda_actor: Dict[str, Any]) -> Dict[str, Any]:
        """
        Merge MITRE and ETDA data for the same actor.
        Also enrich with STIX tactic names.
        """
        self._load_stix()

        # Collect all names with attribution
        all_names = [
            {"name": mitre_group["group_name"], "name_giver": "MITRE"}
        ]
        
        for alias in mitre_group.get("associated_groups", []):
            all_names.append({"name": alias, "name_giver": "MITRE"})

        for name_entry in etda_actor.get("names", []):
            # Skip if already in MITRE names
            name_norm = self._normalize_for_matching(name_entry.get("name", ""))
            if not any(
                self._normalize_for_matching(n["name"]) == name_norm
                for n in all_names
            ):
                all_names.append({
                    "name": name_entry["name"],
                    "name_giver": name_entry.get("name-giver", "ETDA")
                })

        # Determine country
        country = self._resolve_country(mitre_group, etda_actor)

        # Extract first/last seen dates
        first_seen = self._extract_first_seen(mitre_group, etda_actor)
        last_seen = self._extract_last_seen(mitre_group, etda_actor)

        # Parse techniques and enrich with STIX tactics
        techniques = self._enrich_techniques(
            mitre_group.get("techniques_used", [])
        )

        # Parse malware and tools
        malware, tools = self._parse_software(mitre_group.get("software_used", []))

        # Parse references
        references = self._merge_references(mitre_group, etda_actor)

        # Parse operations
        operations = self._parse_operations(etda_actor.get("operations", []))

        unified = {
            "primary_name": mitre_group["group_name"],
            "group_id": mitre_group["group_id"],
            "stix_id": mitre_group.get("stix_id"),
            "uuid": etda_actor.get("uuid"),
            "all_names": all_names,
            "aliases": [n["name"] for n in all_names if n["name"] != mitre_group["group_name"]],
            "country": country["value"],
            "country_source": country["source"],
            "motivation": etda_actor.get("motivation"),
            "sponsor": None,
            "first_seen": first_seen,
            "last_seen": last_seen,
            "target_sectors": etda_actor.get("observed-sectors", []),
            "target_countries": etda_actor.get("observed-countries", []),
            "techniques": techniques,
            "malware": malware,
            "tools": tools,
            "etda_tools": etda_actor.get("tools", []),
            "operations": operations,
            "references": references,
            "descriptions": {
                "mitre": mitre_group.get("description"),
                "etda": etda_actor.get("description"),
                "stix": None,
            },
            "sources_present": ["MITRE", "ETDA"],
            "data_gaps": [],
        }

        return unified

    def _from_mitre_only(self, mitre_group: Dict[str, Any]) -> Dict[str, Any]:
        """Create unified record from MITRE data only (no ETDA match)."""
        self._load_stix()

        all_names = [
            {"name": mitre_group["group_name"], "name_giver": "MITRE"}
        ]
        for alias in mitre_group.get("associated_groups", []):
            all_names.append({"name": alias, "name_giver": "MITRE"})

        techniques = self._enrich_techniques(mitre_group.get("techniques_used", []))
        malware, tools = self._parse_software(mitre_group.get("software_used", []))
        references = self._merge_references(mitre_group, None)

        first_seen = self._extract_year(mitre_group.get("created"))
        last_seen = self._extract_year(mitre_group.get("modified"))

        unified = {
            "primary_name": mitre_group["group_name"],
            "group_id": mitre_group["group_id"],
            "stix_id": mitre_group.get("stix_id"),
            "uuid": None,
            "all_names": all_names,
            "aliases": [n["name"] for n in all_names if n["name"] != mitre_group["group_name"]],
            "country": [],
            "country_source": None,
            "motivation": None,
            "sponsor": None,
            "first_seen": first_seen,
            "last_seen": last_seen,
            "target_sectors": [],
            "target_countries": [],
            "techniques": techniques,
            "malware": malware,
            "tools": tools,
            "etda_tools": [],
            "operations": [],
            "references": references,
            "descriptions": {
                "mitre": mitre_group.get("description"),
                "etda": None,
                "stix": None,
            },
            "sources_present": ["MITRE"],
            "data_gaps": [],
        }

        return unified

    def _from_etda_only(self, etda_actor: Dict[str, Any]) -> Dict[str, Any]:
        """Create unified record from ETDA data only (no MITRE match)."""
        all_names = [
            {"name": etda_actor["actor"], "name_giver": "ETDA"}
        ]
        for name_entry in etda_actor.get("names", []):
            all_names.append({
                "name": name_entry["name"],
                "name_giver": name_entry.get("name-giver", "ETDA")
            })

        country = etda_actor.get("country", ["[Unknown]"])
        if country == ["[Unknown]"]:
            country = []

        first_seen = etda_actor.get("first-seen")
        last_seen = None

        operations = self._parse_operations(etda_actor.get("operations", []))
        references = self._parse_etda_references(etda_actor)

        unified = {
            "primary_name": etda_actor["actor"],
            "group_id": f"ETDA-{etda_actor['uuid'][:8]}",
            "stix_id": None,
            "uuid": etda_actor.get("uuid"),
            "all_names": all_names,
            "aliases": [n["name"] for n in all_names if n["name"] != etda_actor["actor"]],
            "country": country,
            "country_source": "ETDA",
            "motivation": etda_actor.get("motivation"),
            "sponsor": None,
            "first_seen": first_seen,
            "last_seen": last_seen,
            "target_sectors": etda_actor.get("observed-sectors", []),
            "target_countries": etda_actor.get("observed-countries", []),
            "techniques": [],
            "malware": [],
            "tools": [],
            "etda_tools": etda_actor.get("tools", []),
            "operations": operations,
            "references": references,
            "descriptions": {
                "mitre": None,
                "etda": etda_actor.get("description"),
                "stix": None,
            },
            "sources_present": ["ETDA"],
            "data_gaps": ["MITRE ATT&CK data not available"],
        }

        return unified

    def _resolve_country(self, mitre_group: Dict[str, Any], 
                        etda_actor: Dict[str, Any]) -> Dict[str, Any]:
        """
        Resolve country: prefer ETDA if not "[Unknown]", else parse MITRE.
        Returns {"value": [...], "source": "ETDA"|"MITRE"|"inferred"}
        """
        etda_country = etda_actor.get("country", ["[Unknown]"])
        
        if etda_country and etda_country != ["[Unknown]"]:
            return {"value": etda_country, "source": "ETDA"}

        # Parse MITRE description for country hints
        # (Simple heuristic; a real implementation might use NER)
        return {"value": [], "source": None}

    def _extract_first_seen(self, mitre_group: Dict[str, Any], 
                           etda_actor: Dict[str, Any]) -> Optional[str]:
        """Extract first-seen year."""
        # Prefer ETDA first-seen
        if etda_actor.get("first-seen"):
            return etda_actor["first-seen"]

        # Fall back to MITRE created year
        created = mitre_group.get("created")
        return self._extract_year(created)

    def _extract_last_seen(self, mitre_group: Dict[str, Any], 
                          etda_actor: Dict[str, Any]) -> Optional[str]:
        """Extract last-seen year from MITRE modified."""
        modified = mitre_group.get("modified")
        return self._extract_year(modified)

    def _extract_year(self, iso_timestamp: Optional[str]) -> Optional[str]:
        """Extract year from ISO timestamp."""
        if not iso_timestamp:
            return None
        return iso_timestamp[:4]

    def _enrich_techniques(self, techniques: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Enrich MITRE techniques with STIX tactic names.
        """
        self._load_stix()
        enriched = []

        for tech in techniques:
            technique_id = tech.get("technique_id")
            
            # Look up tactic from STIX
            tactic = None
            if technique_id:
                stix_pattern = self._find_stix_pattern(technique_id)
                if stix_pattern:
                    tactics = stix_pattern.get("tactics", [])
                    if tactics:
                        tactic = tactics[0]  # Use first tactic

            enriched_tech = {
                "id": technique_id,
                "name": tech.get("name"),
                "tactic": tactic,
                "description": tech.get("description", ""),
                "sub_techniques": self._enrich_sub_techniques(
                    tech.get("sub_techniques", [])
                ),
            }
            enriched.append(enriched_tech)

        return enriched

    def _find_stix_pattern(self, technique_id: str) -> Optional[Dict[str, Any]]:
        """Find attack-pattern in STIX data by MITRE ID."""
        self._load_stix()
        
        for stix_id, pattern in self.stix_data.get("attack_patterns", {}).items():
            # STIX IDs look like "attack-pattern--xxx"
            # Extract the MITRE ID from the pattern name if possible
            name = pattern.get("name", "")
            # Very simple heuristic: if name starts with technique_id, match it
            if name.startswith(technique_id):
                return pattern

        return None

    def _enrich_sub_techniques(self, sub_techniques: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Enrich sub-techniques."""
        enriched = []
        for sub_tech in sub_techniques:
            enriched.append({
                "id": sub_tech.get("id"),
                "name": sub_tech.get("name"),
            })
        return enriched

    def _parse_software(self, software_list: List[Dict[str, Any]]) -> tuple:
        """Separate software into malware and tools."""
        malware = []
        tools = []

        for soft in software_list:
            item = {
                "id": soft.get("id"),
                "name": soft.get("name"),
                "description": soft.get("description", ""),
            }

            if soft.get("type") == "malware":
                malware.append(item)
            else:
                tools.append(item)

        return malware, tools

    def _merge_references(self, mitre_group: Dict[str, Any], 
                         etda_actor: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Merge MITRE and ETDA references, deduplicate by URL."""
        references = []
        seen_urls = set()

        # MITRE references
        for ref in mitre_group.get("references", []):
            url = ref.get("url")
            if url and url not in seen_urls:
                seen_urls.add(url)
                references.append({
                    "title": ref.get("source"),
                    "url": url,
                    "citation": ref.get("description"),
                    "source": "MITRE",
                })

        # ETDA references
        if etda_actor:
            for url in etda_actor.get("information", []):
                if url not in seen_urls:
                    seen_urls.add(url)
                    references.append({
                        "url": url,
                        "source": "ETDA",
                    })

        return references

    def _parse_etda_references(self, etda_actor: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Parse ETDA references only."""
        references = []
        for url in etda_actor.get("information", []):
            references.append({
                "url": url,
                "source": "ETDA",
            })
        return references

    def _parse_operations(self, operations_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Parse ETDA operations.
        Extract date, activity text, and parse URL if present.
        """
        parsed = []

        for op in operations_list:
            date = op.get("date", "")
            activity = op.get("activity", "")

            # Extract URL from activity text (simple regex)
            url = None
            url_match = re.search(r"https?://[^\s]+", activity)
            if url_match:
                url = url_match.group(0)

            # Extract operation name (first line before description)
            op_name = activity.split("\n")[0].strip() if activity else ""

            parsed.append({
                "date": date,
                "activity": op_name or "Operation",
                "url": url,
            })

        return parsed
