from __future__ import annotations

from typing import Any

from parsers.base_parser import BaseParser


class ETDAActorParser(BaseParser):
    def parse(self) -> list[dict[str, Any]]:
        data = self.load()
        records = data if isinstance(data, list) else data.get("values") or data.get("data", [])
        parsed: list[dict[str, Any]] = []
        for row in records:
            name = row.get("name") or row.get("group_name") or row.get("threat_actor") or row.get("actor")
            if not name:
                continue
            aliases = row.get("aliases") or row.get("aka")
            if not aliases and isinstance(row.get("names"), list):
                aliases = [x.get("name") for x in row.get("names", []) if isinstance(x, dict) and x.get("name")]
            parsed.append(
                {
                    "name": name,
                    "aliases": aliases or [],
                    "description": row.get("description") or row.get("summary"),
                    "country": (row.get("country")[0] if isinstance(row.get("country"), list) and row.get("country") else row.get("country")) or row.get("origin_country") or "Unknown",
                    "motivation": row.get("motivation") or [],
                    "tools": row.get("tools") or [],
                    "malware": row.get("malware") or [],
                    "operations": row.get("operations") or row.get("campaigns") or [],
                    "sectors": row.get("sectors") or row.get("targets") or row.get("observed-sectors") or [],
                    "references": row.get("references") or row.get("sources") or row.get("information") or [],
                    "raw": row,
                }
            )
        return parsed
