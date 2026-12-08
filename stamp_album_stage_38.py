# === Stage 38: Миграции схемы ===
# Project: StampAlbum
"""Chain of migration functions to evolve the StampAlbum data schema.

Each migration transforms the current schema state into the next one.
Migrations are applied in order via a registry keyed by target version.
Only the standard library is used; no external project code is imported.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, Tuple

SCHEMA_VERSION = 3

MigrationFn = Callable[["SchemaState"], "SchemaState"]

Registry = Dict[int, MigrationFn]

# A migration is a small, self-contained function that performs a single
# schema transformation. It receives the whole state and returns the new
# state, leaving the input untouched.
Migration = Callable[["SchemaState"], "SchemaState"]

# The state that flows through the migration chain. It holds the raw data
# plus a record of which migrations have already run.
State = Dict[str, object]


@dataclass
class Stamp:
    """A single postage stamp."""

    name: str
    country: str
    year: int
    denomination: str
    # catalog numbers and exchange offers are optional and added by later
    # migrations as the schema evolves.
    catalog_number: Optional[str] = None
    offers: List[str] = field(default_factory=list)


@dataclass
class Exchange:
    """A proposed exchange between two collectors."""

    stamp_id: str
    partner: str
    offer: str


class StampAlbum:
    """A stamp album that stores stamps and exchanges."""

    def __init__(self) -> None:
        self.stamps: List[Stamp] = []
        self.exchanges: List[Exchange] = []
        self.version: int = 1

    def add_stamp(self, stamp: Stamp) -> None:
        self.stamps.append(stamp)

    def add_exchange(self, exchange: Exchange) -> None:
        self.exchanges.append(exchange)

    def migrate(self, target_version: int) -> None:
        """Apply every pending migration up to the requested version."""

        if target_version < 1:
            raise ValueError("target_version must be >= 1")

        for version in range(1, target_version + 1):
            self._apply_migration(version)

    def _apply_migration(self, version: int) -> None:
        handler = _MIGRATIONS.get(version)
        if handler is None:
            raise KeyError(f"no migration defined for version {version}")
        handler(self)
        self.version = version


# ---------------------------------------------------------------------------
# Migrations
# ---------------------------------------------------------------------------

def _migrate_v1_add_catalog():
    """Version 1 -> 2: enrich each stamp with a catalog number."""

    for stamp in album.stamps:
        stamp.catalog_number = "CAT-" + stamp.name.upper()


def _migrate_v2_normalize_country():
    """Version 2 -> 3: normalize country names to lowercase."""

    for stamp in album.stamps:
        stamp.country = stamp.country.lower()


def _migrate_v3_add_offers():
    """Version 3 -> 4: record exchange offers as a list on each stamp."""

    for stamp in album.stamps:
        stamp.offers = list(stamp._offers) if hasattr(stamp, "_offers") else []


# The registry maps a target version to the function that produces it.
_MIGRATIONS: Registry = {
    2: _migrate_v1_add_catalog,
    3: _migrate_v2_normalize_country,
    4: _migrate_v3_add_offers,
}


# The album used by the migrations above. In a real project this would be
# passed in or persisted; here it is a module-level instance so the small
# demo migrations have something to operate on.
album = StampAlbum()
