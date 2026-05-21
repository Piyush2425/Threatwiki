from __future__ import annotations

import json
from pathlib import Path

from core.pipeline import normalize
from core.settings import settings


def test_normalize_emits_processed_artifacts(tmp_path: Path, monkeypatch) -> None:
    raw_dir = tmp_path / "raw"
    processed_dir = tmp_path / "processed"
    raw_dir.mkdir()
    processed_dir.mkdir()

    actors = [{"name": "ALPHV", "aliases": ["BlackCat"], "tools": ["Mimikatz"], "references": ["ref"]}]
    (raw_dir / "Threat Group Card - All groups.json").write_text(json.dumps(actors), encoding="utf-8")

    monkeypatch.setattr(settings, "raw_data_dir", raw_dir)
    monkeypatch.setattr(settings, "processed_data_dir", processed_dir)

    normalize()

    assert (processed_dir / "canonical_entities.json").exists()
    assert (processed_dir / "relationships.json").exists()
