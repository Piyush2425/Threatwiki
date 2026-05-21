from __future__ import annotations

from core.normalization.canonical import canonical_id, normalize_aliases


def test_canonical_id_stability() -> None:
    assert canonical_id("ALPHV") == "alphv"
    assert canonical_id(" Scattered Spider ") == "scattered-spider"


def test_alias_normalization() -> None:
    aliases = normalize_aliases("ALPHV", ["BlackCat", "blackcat", "  ", "ALPHV"])
    assert aliases == ["BlackCat"]
