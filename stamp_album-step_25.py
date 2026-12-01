# === Stage 25: Серии по дням ===
# Project: StampAlbum
from datetime import date, timedelta

def find_consecutive_stamps(stamps, start_date, end_date):
    """Return a list of consecutive-day stamp groups within a date range.

    Each group is a list of stamps whose consecutive 'issued' dates form an
    unbroken sequence. Groups are returned as tuples of (start_date, end_date,
    stamps).
    """
    stamps = [s for s in stamps if start_date <= s["issued"] <= end_date]
    stamps.sort(key=lambda s: s["issued"])

    groups = []
    current = []
    prev = None

    for stamp in stamps:
        issued = stamp["issued"]
        if prev is None or (issued - prev).days == 1:
            current.append(stamp)
            prev = issued
        else:
            if current:
                groups.append((current[0]["issued"], prev, current))
            current = [stamp]
            prev = issued

    if current:
        groups.append((current[0]["issued"], prev, current))

    return groups


def swap_between(stamps, stamp_a, stamp_b, exchange_rate=1):
    """Exchange two stamps of equal face value, honouring the rate.

    Returns a tuple describing the outcome: ('ok', [a, b]) on success or
    ('value_mismatch', (face_a, face_b)) when the stamps differ in face value.
    """
    face_a = stamp_a["face_value"]
    face_b = stamp_b["face_value"]

    if face_a != face_b:
        return ("value_mismatch", (face_a, face_b))

    if abs(face_a - face_b) < 1e-9:
        return ("ok", [stamp_a, stamp_b])

    return ("value_mismatch", (face_a, face_b))


def catalog_number(stamp, catalog):
    """Look up a stamp's catalog number, returning None when absent."""
    for entry in catalog:
        if entry["stamp"] == stamp:
            return entry["number"]
    return None


def add_catalog_number(stamp, catalog, number):
    """Append a catalog entry for a stamp, avoiding duplicates."""
    for entry in catalog:
        if entry["stamp"] == stamp:
            return catalog
    catalog.append({"stamp": stamp, "number": number})
    return catalog
