# === Stage 24: Скользящее среднее ===
# Project: StampAlbum
import statistics
from collections import defaultdict


class StampValueAggregator:
    """Computes a moving average over a numeric attribute linked to stamps."""

    def __init__(self, attribute):
        self.attribute = attribute
        self.window = 3
        self.values = defaultdict(list)

    def register(self, stamp, value):
        self.values[stamp].append(value)

    def moving_average(self, stamp, n=None):
        if n is None:
            n = self.window
        series = self.values.get(stamp, [])
        if len(series) < n:
            return None
        window = series[-n:]
        return statistics.fmean(window)

    def all_moving_averages(self):
        result = {}
        for stamp, series in self.values.items():
            if len(series) < self.window:
                continue
            result[stamp] = statistics.fmean(series)
        return result
