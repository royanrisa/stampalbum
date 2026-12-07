# === Stage 35: Импорт из CSV ===
# Project: StampAlbum
"""StampAlbum - Step 35: CSV import from a string.

Parses a CSV block (header + rows) into a list of Stamp objects.
Headers are matched by name (case-insensitive, whitespace stripped).
Blank lines are skipped. Pure standard-library implementation.
"""

from __future__ import annotations

import csv
import io

__all__ = ["parse_stamps_from_csv", "STAMP_COLUMNS"]


STAMP_COLUMNS = ("name", "country", "year", "denomination")


def parse_stamps_from_csv(csv_text: str) -> list:
    """Parse a CSV string into a list of Stamp dictionaries.

    Each row becomes a dict with keys from STAMP_COLUMNS.
    Header matching is case-insensitive and tolerant of surrounding
    whitespace. Empty rows (all fields blank) are skipped.
    """
    reader = csv.reader(io.StringIO(csv_text))
    rows = list(reader)

    if not rows:
        return []

    header = [h.strip().lower() for h in rows[0]]
    index = {name: header.index(name) for name in STAMP_COLUMNS if name in header}
    missing = [c for c in STAMP_COLUMNS if c not in index]
    if missing:
        raise ValueError(
            f"CSV header is missing required columns: {', '.join(missing)}"
        )

    stamps = []
    for row in rows[1:]:
        if _is_blank(row):
            continue
        stamp = {}
        for column in STAMP_COLUMNS:
            i = index[column]
            raw = row[i] if i < len(row) else ""
            stamp[column] = raw.strip() if raw else raw
        stamps.append(stamp)

    return stamps


def _is_blank(row) -> bool:
    return all((cell or "").strip() == "" for cell in row)
