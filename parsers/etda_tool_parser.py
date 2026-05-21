from __future__ import annotations

from parsers.base_parser import BaseParser


class ETDAToolParser(BaseParser):
    def parse(self) -> list[dict]:
        data = self.load()
        records = data if isinstance(data, list) else data.get("values") or data.get("data", [])
        parsed: list[dict] = []
        for row in records:
            name = row.get("name") or row.get("tool_name") or row.get("tool")
            if not name:
                continue
            aliases = row.get("aliases")
            if not aliases and isinstance(row.get("names"), list):
                aliases = [x.get("name") for x in row.get("names", []) if isinstance(x, dict) and x.get("name")]
            parsed.append(
                {
                    "name": name,
                    "aliases": aliases or [],
                    "description": row.get("description") or row.get("summary"),
                    "references": row.get("references") or row.get("sources") or row.get("information") or [],
                    "raw": row,
                }
            )
        return parsed
