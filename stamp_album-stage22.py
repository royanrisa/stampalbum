# === Stage 22: Месячный отчёт ===
# Project: StampAlbum
from datetime import datetime, timedelta
from collections import Counter


class MonthlyReport:
    def __init__(self, transactions, reference_date=None):
        self.reference_date = reference_date or datetime.now()
        self.current_month = self.reference_date.strftime("%Y-%m")
        self._transactions = transactions or []

    def _month_key(self, dt):
        return dt.strftime("%Y-%m")

    def _current_period(self):
        return [t for t in self._transactions if self._month_key(t.date) == self.current_month]

    def _previous_period(self):
        previous = self.reference_date - timedelta(days=1)
        while previous.month == 1 and previous.year > 1:
            previous = previous - timedelta(days=1)
        return [t for t in self._transactions if self._month_key(t.date) == previous.strftime("%Y-%m")]

    def total_count(self, period):
        return len(period)

    def new_stamps(self, period):
        return [t for t in period if t.type == "acquired"]

    def exchanged_stamps(self, period):
        return [t for t in period if t.type == "exchanged"]

    def total_value(self, period, price_of):
        return sum(price_of(t.stamp) for t in period if t.type == "acquired")

    def stamps_by_country(self, period):
        return Counter(t.stamp.country for t in period if t.type == "acquired")

    def stamps_by_series(self, period):
        return Counter(t.stamp.series for t in period if t.type == "acquired")

    def stamps_by_year(self, period):
        return Counter(t.stamp.year for t in period if t.type == "acquired")

    def compare_to_previous(self, metric):
        current = metric(self._current_period())
        previous = metric(self._previous_period())
        delta = current - previous
        return {
            "current": current,
            "previous": previous,
            "delta": delta,
            "percent": round((delta / previous * 100) if previous else 0.0, 2),
        }

    def summary(self, price_of):
        current = self._current_period()
        previous = self._previous_period()
        return {
            "month": self.current_month,
            "total_transactions": self.total_count(current),
            "new_stamps": len(self.new_stamps(current)),
            "exchanged_stamps": len(self.exchanged_stamps(current)),
            "total_value": self.total_value(current, price_of),
            "top_country": self.stamps_by_country(current).most_common(1)[0][0] if self.stamps_by_country(current) else None,
            "top_series": self.stamps_by_series(current).most_common(1)[0][0] if self.stamps_by_series(current) else None,
            "acquisitions_growth": self.compare_to_previous(lambda p: len(self.new_stamps(p))),
            "value_growth": self.compare_to_previous(lambda p: self.total_value(p, price_of)),
        }


class Transaction:
    def __init__(self, stamp, type, date):
        self.stamp = stamp
        self.type = type
        self.date = date


if __name__ == "__main__":
    stamps = [
        ("Soviet Union 1965", "Soviet Union", 1965, 25),
        ("France 1966", "France", 1966, 30),
        ("Germany 1967", "Germany", 1967, 40),
        ("Japan 1968", "Japan", 1968, 35),
    ]
    price_of = lambda s: s[3]

    transactions = [
        Transaction(stamps[0], "acquired", datetime(2024, 1, 15)),
        Transaction(stamps[1], "acquired", datetime(2024, 1, 20)),
        Transaction(stamps[2], "exchanged", datetime(2024, 1, 25)),
        Transaction(stamps[3], "acquired", datetime(2024, 2, 10)),
        Transaction(stamps[0], "acquired", datetime(2024, 2, 12)),
        Transaction(stamps[2], "exchanged", datetime(2024, 2, 18)),
    ]

    report = MonthlyReport(transactions, reference_date=datetime(2024, 3, 1))
    print(report.summary(price_of))
