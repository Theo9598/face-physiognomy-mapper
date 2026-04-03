from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from face_physiognomy_mapper.config import ROOT_DIR


LOOKUP_PATH = ROOT_DIR / "data" / "classical_lookup.json"


@lru_cache(maxsize=1)
def load_lookup_db() -> dict:
    return json.loads(LOOKUP_PATH.read_text(encoding="utf-8"))


def lookup_terms(terms: list[str]) -> dict:
    db = load_lookup_db()
    indexed = {entry["modern_term"]: entry for entry in db["terms"]}

    matches = []
    missing = []
    for term in terms:
        entry = indexed.get(term)
        if entry is None:
            missing.append(term)
        else:
            matches.append(entry)

    return {
        "metadata": db["metadata"],
        "matches": matches,
        "missing_terms": missing,
    }
