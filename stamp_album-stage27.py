# === Stage 27: Сравнение периодов ===
# Project: StampAlbum
"""StampAlbum stage 27: compare two periods by key indicators."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

__all__ = ["Period", "compare_periods", "PeriodComparison"]


@dataclass(frozen=True)
class Period:
    """A time span identified by a start and end year."""

    start: int
    end: int

    @property
    def length(self) -> int:
        """Number of years covered by the period."""

        return self.end - self.start + 1


@dataclass(frozen=True)
class PeriodComparison:
    """Result of comparing two periods."""

    better: str
    worse: str
    reason: str


def _count_by_year(
    stamps: Iterable["object"],
    key: str,
    start: int,
    end: int,
) -> dict[int, int]:
    """Count stamps matching key within a year range."""

    counts: dict[int, int] = {}
    for stamp in stamps:
        value = getattr(stamp, key, None)
        if isinstance(value, int) and start <= value <= end:
            counts[value] = counts.get(value, 0) + 1
    return counts


def _indicator(period: Period, stamps: Iterable["object"], key: str,
               higher: bool) -> float:
    """Compute an indicator value for a period."""

    counts = _count_by_year(stamps, key, period.start, period.end)
    if not counts:
        return 0.0
    total = period.length
    return sum(counts.values()) / total


def compare_periods(
    period_a: Period,
    period_b: Period,
    stamps: Iterable["object"],
    *,
    density: bool = True,
    average_denomination: bool = False,
) -> PeriodComparison:
    """Compare two periods by key indicators.

    Args:
        period_a: First period to compare.
        period_b: Second period to compare.
        stamps: Collection of stamp objects with 'year' and 'denomination'.
        density: If True, compare stamp density (higher is better).
        average_denomination: If True, compare average denomination
            (higher is better).

    Returns:
        A PeriodComparison describing which period is better and why.
    """

    if period_a.end < period_a.start or period_b.end < period_b.start:
        raise ValueError("Period start must not exceed period end.")
    if period_a.start > period_b.start or period_b.end > period_a.end:
        raise ValueError("Periods must not overlap.")

    density_a = _indicator(period_a, stamps, "year", True)
    density_b = _indicator(period_b, stamps, "year", True)
    denom_a = _indicator(period_a, stamps, "denomination", False)
    denom_b = _indicator(period_b, stamps, "denomination", False)

    if density_a != density_b and average_denomination:
        if denom_a > denom_b:
            return PeriodComparison(period_a, period_b, "higher average denomination")
        if denom_b > denom_a:
            return PeriodComparison(period_b, period_a, "higher average denomination")
        return PeriodComparison(period_a, period_b, "equal average denomination")

    if density_a > density_b:
        return PeriodComparison(period_a, period_b, "higher stamp density")
    if density_b > density_a:
        return PeriodComparison(period_b, period_a, "higher stamp density")

    return PeriodComparison(period_a, period_b, "equal indicators")
