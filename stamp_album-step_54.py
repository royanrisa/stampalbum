# === Stage 54: Напоминания ===
# Project: StampAlbum
from datetime import date


class Reminder:
    """A due-date reminder attached to a stamp."""

    def __init__(self, stamp_id, due_date):
        self.stamp_id = stamp_id
        self.due_date = due_date

    def is_overdue(self, today=None):
        if today is None:
            today = date.today()
        return self.due_date < today


class StampBook:
    """Minimal stamp book supporting reminders and overdue listing."""

    def __init__(self):
        self.stamps = {}
        self.reminders = []

    def add_stamp(self, name, country, year, value):
        stamp_id = len(self.stamps) + 1
        self.stamps[stamp_id] = {
            "name": name,
            "country": country,
            "year": year,
            "value": value,
        }
        return stamp_id

    def add_reminder(self, stamp_id, due_date):
        self.reminders.append(Reminder(stamp_id, due_date))

    def list_overdue(self, today=None):
        today = today or date.today()
        return [r for r in self.reminders if r.is_overdue(today)]
