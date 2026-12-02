# === Stage 29: Взвешенный рейтинг ===
# Project: StampAlbum
"""Rating module for StampAlbum.

Computes a weighted rating of a stamp from several indicators with
configurable weights. Standard library only, no external dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Indicator:
    name: str
    value: float
    weight: float = 1.0
    max_value: Optional[float] = None

    def normalized_value(self) -> float:
        if self.max_value is None or self.max_value <= 0:
            return float(self.value)
        return self.value / self.max_value


@dataclass(frozen=True)
class RatingConfig:
    indicators: List[str]
    weights: Dict[str, float]
    max_values: Dict[str, Optional[float]] = field(default_factory=dict)

    def build(self, stamp) -> List[Indicator]:
        return [
            Indicator(
                name=indicator,
                value=float(getattr(stamp, indicator, 0.0)),
                weight=self.weights.get(indicator, 1.0),
                max_value=self.max_values.get(indicator),
            )
            for indicator in self.indicators
        ]


def compute_weighted_rating(stamp, config: RatingConfig) -> float:
    indicators = config.build(stamp)
    total_weight = sum(indicator.weight for indicator in indicators)
    if total_weight <= 0:
        return 0.0
    weighted_sum = sum(
        indicator.normalized_value() * indicator.weight
        for indicator in indicators
    )
    return weighted_sum / total_weight


def rank_stamps(stamps, config: RatingConfig) -> List[tuple]:
    return sorted(
        ((compute_weighted_rating(stamp, config), stamp) for stamp in stamps),
        key=lambda pair: pair[0],
        reverse=True,
    )
