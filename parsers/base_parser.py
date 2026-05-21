from __future__ import annotations

import json
import logging
import re
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


class BaseParser(ABC):
    def __init__(self, source_path: Path) -> None:
        self.source_path = source_path

    def load(self) -> Any:
        raw_text = self.source_path.read_text(encoding="utf-8")
        try:
            return json.loads(raw_text)
        except json.JSONDecodeError as exc:
            repaired = self._repair_known_etda_json_issues(raw_text)
            if repaired == raw_text:
                raise
            logger.warning(
                "Recovered malformed JSON for %s at line %s column %s using safe repair rules.",
                self.source_path,
                exc.lineno,
                exc.colno,
            )
            return json.loads(repaired)

    @staticmethod
    def _repair_known_etda_json_issues(raw_text: str) -> str:
        # ETDA tool feeds sometimes include bare URLs in arrays instead of JSON strings.
        # Example invalid line: `https://example.com/`
        pattern = re.compile(r'^(?P<indent>\s*)(?P<url>https?://[^\s",\]]+)(?P<comma>\s*,?)\s*$', re.MULTILINE)
        return pattern.sub(lambda m: f'{m.group("indent")}"{m.group("url")}"{m.group("comma")}', raw_text)

    @abstractmethod
    def parse(self) -> list[dict[str, Any]]:
        raise NotImplementedError
