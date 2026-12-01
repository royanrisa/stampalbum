# === Stage 26: Топ записей ===
# Project: StampAlbum
def top_records(records, key, limit):
    """Return the top `limit` records sorted by `key` in descending order.

    Args:
        records: iterable of stamp dicts containing at least the `key` field.
        key: field name to rank by (e.g. "year", "face_value").
        limit: how many records to return; defaults to the whole collection.

    Returns:
        A new list of records ordered from highest to lowest `key`.
    """
    if limit is None:
        return sorted(records, key=lambda rec: rec.get(key, 0), reverse=True)

    return sorted(records, key=lambda rec: rec.get(key, 0), reverse=True)[:limit]


def top_by_year(records, limit):
    """Return the `limit` stamps with the most recent issue year."""
    return top_records(records, "year", limit)


def top_by_face_value(records, limit):
    """Return the `limit` stamps with the highest face value."""
    return top_records(records, "face_value", limit)


def top_by_country(records, limit):
    """Return the `limit` stamps from the countries with the most issues."""
    return top_records(records, "country", limit)


if __name__ == "__main__":
    sample = [
        {"name": "Soviet Union", "country": "USSR", "year": 1960, "face_value": 1.0},
        {"name": "USA", "country": "USA", "year": 1975, "face_value": 0.5},
        {"name": "Germany", "country": "Germany", "year": 1980, "face_value": 2.0},
        {"name": "France", "country": "France", "year": 1990, "face_value": 1.5},
    ]
    print(top_by_year(sample, 3))
    print(top_by_face_value(sample, 2))
