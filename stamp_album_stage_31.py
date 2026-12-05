# === Stage 31: Что требует внимания ===
# Project: StampAlbum
from datetime import datetime

NOTICE_THRESHOLD_DAYS = 30
STUCK_THRESHOLD_DAYS = 14

def _parse_date(value):
    if value is None:
        return None
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y", "%d %b %Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    return None

def _days_since(date_value, now=None):
    if date_value is None:
        return None
    if now is None:
        now = datetime.now().date()
    return (now - date_value).days

def summary_needing_attention(records, now=None):
    expired = []
    stuck = []
    incomplete = []

    for record in records:
        if record is None:
            continue

        if not record.get("country"):
            incomplete.append({"type": "incomplete", "record": record,
                               "reason": "missing country"})
        if not record.get("year"):
            incomplete.append({"type": "incomplete", "record": record,
                               "reason": "missing year"})
        if not record.get("series"):
            incomplete.append({"type": "incomplete", "record": record,
                               "reason": "missing series"})

        exchange = record.get("exchange")
        posted = _parse_date(exchange.get("posted")) if exchange else None
        if posted is not None:
            days = _days_since(posted, now)
            if days is not None and days > NOTICE_THRESHOLD_DAYS:
                expired.append({"type": "expired", "record": record,
                                "posted": posted, "days": days})

        if exchange and not exchange.get("received"):
            created = _parse_date(exchange.get("created"))
            if created is not None:
                days = _days_since(created, now)
                if days is not None and days > STUCK_THRESHOLD_DAYS:
                    stuck.append({"type": "stuck", "record": record,
                                  "created": created, "days": days})

    return {
        "expired": expired,
        "stuck": stuck,
        "incomplete": incomplete,
    }
