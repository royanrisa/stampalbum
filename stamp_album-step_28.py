# === Stage 28: Ключевые метрики ===
# Project: StampAlbum
"""StampAlbum: key project metrics and their tidy presentation.

This module is self-contained. It relies only on the standard library and
does not import anything from the rest of the project, so it can be dropped
in and used on its own.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional


@dataclass
class StampAlbumMetrics:
    """Aggregated, project-wide metrics for the StampAlbum.

    The fields are computed once from the whole collection and then reused
    by :meth:`report` to produce a compact, human-readable summary.
    """

    stamps: List[object] = field(default_factory=list)
    swaps: List[object] = field(default_factory=list)

    def count_stamps(self) -> int:
        return len(self.stamps)

    def count_swaps(self) -> int:
        return len(self.swaps)

    def distinct_countries(self) -> int:
        countries: Counter[str] = Counter()
        for stamp in self.stamps:
            country = getattr(stamp, "country", None)
            if country is not None:
                countries[country] += 1
        return len(countries)

    def country_breakdown(self) -> Dict[str, int]:
        countries: Counter[str] = Counter()
        for stamp in self.stamps:
            country = getattr(stamp, "country", None)
            if country is not None:
                countries[country] += 1
        return dict(countries.most_common())

    def year_span(self) -> Optional[tuple[int, int]]:
        years: List[int] = []
        for stamp in self.stamps:
            year = getattr(stamp, "year", None)
            if isinstance(year, int):
                years.append(year)
        if not years:
            return None
        return min(years), max(years)

    def most_common_year(self) -> Optional[int]:
        years: Counter[int] = Counter()
        for stamp in self.stamps:
            year = getattr(stamp, "year", None)
            if isinstance(year, int):
                years[year] += 1
        return years.most_common(1)[0][0] if years else None

    def most_common_country(self) -> Optional[str]:
        countries: Counter[str] = Counter()
        for stamp in self.stamps:
            country = getattr(stamp, "country", None)
            if country is not None:
                countries[country] += 1
        return countries.most_common(1)[0][0] if countries else None

    def swap_ratio(self) -> float:
        """Ratio of swaps to stamps, capped at 1.0 and rounded for display."""
        stamps = self.count_stamps()
        if stamps == 0:
            return 0.0
        return round(min(self.count_swaps() / stamps, 1.0), 3)

    def report(self) -> str:
        """Return a neatly formatted metrics summary as a string."""
        lines: List[str] = []
        lines.append("StampAlbum metrics")
        lines.append("==================")
        lines.append(f"Total stamps:     {self.count_stamps()}")
        lines.append(f"Total swaps:      {self.count_swaps()}")
        lines.append(f"Distinct countries: {self.distinct_countries()}")
        lines.append(
            "Top country:      "
            f"{self.most_common_country() or 'n/a'} "
            f"({self.country_breakdown()})"
        )
        span = self.year_span()
        if span is not None:
            lines.append(f"Year range:       {span[0]} - {span[1]}")
        top_year = self.most_common_year()
        lines.append(
            "Most common year: "
            f"{top_year if top_year is not None else 'n/a'} "
            f"({years_count if (years_count := self._year_count(top_year)) else 0})"
        )
        lines.append(f"Swap ratio:       {self.swap_ratio()}")
        return "\n".join(lines)

    @staticmethod
    def _year_count(year: Optional[int]) -> int:
        if year is None:
            return 0
        count = 0
        for stamp in _iter_stamps():
            if getattr(stamp, "year", None) == year:
                count += 1
        return count


def _iter_stamps() -> Iterable[object]:
    for stamp in StampAlbumMetrics.__dict__.values():
        if isinstance(stamp, list):
            yield from stamp
