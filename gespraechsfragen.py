"""Zero-dependency loader for 405 German conversation prompts across 10 categories (CC BY 4.0)."""

from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any

_DATA_PATH = Path(__file__).resolve().parent / "gespraechsfragen.json"


def load_fragen() -> list[dict[str, Any]]:
    """Return all 405 German conversation questions."""
    with _DATA_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def list_kategorien() -> list[dict[str, Any]]:
    """Return all 10 categories with slug, name, count and source URL."""
    seen: dict[str, dict[str, Any]] = {}
    for row in load_fragen():
        slug = row["kategorie_slug"]
        if slug not in seen:
            seen[slug] = {
                "slug": slug,
                "kategorie": row["kategorie"],
                "anzahl": 0,
                "quelle_url": row["quelle_url"],
            }
        seen[slug]["anzahl"] += 1
    return list(seen.values())


def get_kategorie(slug: str) -> list[dict[str, Any]]:
    """Return all questions for a given category slug (e.g. 'tiefe-fragen-fuer-paare')."""
    needle = slug.strip().lower()
    return [row for row in load_fragen() if row["kategorie_slug"].lower() == needle]


def random_frage(slug: str | None = None, seed: int | None = None) -> dict[str, Any]:
    """Return a single random question, optionally filtered by category slug."""
    pool = get_kategorie(slug) if slug else load_fragen()
    if not pool:
        raise ValueError(f"Unknown category slug: {slug}")
    rng = random.Random(seed) if seed is not None else random
    return rng.choice(pool)
