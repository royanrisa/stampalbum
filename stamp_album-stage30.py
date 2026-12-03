# === Stage 30: Активность по дням недели ===
# Project: StampAlbum
from collections import Counter


class ActivityMap:
    """Textual activity map of stamp-exchange days grouped by weekday."""

    WEEKDAYS = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]

    def __init__(self, exchange_days):
        self._days = list(exchange_days)

    def build(self):
        counts = Counter(self._days)
        return {
            weekday: counts.get(weekday, 0)
            for weekday in self.WEEKDAYS
        }

    def render(self, width=20):
        counts = self.build()
        lines = [f"Activity by weekday (exchange days):"]
        for weekday in self.WEEKDAYS:
            bar = "#" * min(counts[weekday], width)
            lines.append(
                f"  {weekday:<9} {counts[weekday]:<3} {bar}"
            )
        return "\n".join(lines)


def make_activity_map(exchange_days):
    return ActivityMap(exchange_days)
