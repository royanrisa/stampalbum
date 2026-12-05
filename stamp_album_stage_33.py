# === Stage 33: Экспорт в JSON ===
# Project: StampAlbum
"""StampAlbum - module for exporting stamp data to a JSON string."""

import json
from collections import OrderedDict


def to_json_string(data, *, indent=2, sort_keys=True, ensure_ascii=False):
    """Serialize data into a JSON string with indentation and sorted keys.

    Parameters:
        data: The object to serialize (dict, list, or primitive).
        indent: Number of spaces for indentation. Default is 2.
        sort_keys: Whether to sort dictionary keys. Default is True.
        ensure_ascii: Whether to escape non-ASCII characters.
                      Default is False to keep country names readable.

    Returns:
        A JSON-encoded string representing the given data.
    """
    return json.dumps(
        data,
        indent=indent,
        sort_keys=sort_keys,
        ensure_ascii=ensure_ascii,
    )


def stamp_to_json(stamp):
    """Export a single stamp record to a JSON string.

    The stamp is a mapping with fields: name, country, year, and value.
    Keys are sorted for a stable, readable output.

    Parameters:
        stamp: A mapping describing a stamp.

    Returns:
        A JSON string with the stamp fields.
    """
    return to_json_string(stamp, indent=2, sort_keys=True, ensure_ascii=False)


def stamps_to_json(stamps, *, sort_by=None):
    """Export a collection of stamp records to a JSON string.

    The collection may be a list of stamp mappings or an ordered mapping.
    Records can optionally be sorted by a given key.

    Parameters:
        stamps: A list or mapping of stamp records.
        sort_by: Optional key to sort records by. Default is None.

    Returns:
        A JSON string with all stamp records.
    """
    if isinstance(stamps, dict):
        records = list(stamps.values())
    else:
        records = list(stamps)

    if sort_by is not None:
        records = sorted(records, key=lambda stamp: stamp[sort_by])

    return to_json_string(records, indent=2, sort_keys=True, ensure_ascii=False)


def exchange_to_json(exchanges):
    """Export a list of trades to a JSON string.

    Each trade is a mapping describing an exchange between two stamps.

    Parameters:
        exchanges: A list of trade mappings.

    Returns:
        A JSON string with all trade records.
    """
    return stamps_to_json(exchanges)


def dumps(data, *, indent=2, sort_keys=True, ensure_ascii=False):
    """Convenience wrapper for to_json_string."""
    return to_json_string(data, indent=indent, sort_keys=sort_keys, ensure_ascii=ensure_ascii)


if __name__ == "__main__":
    sample = [
        {"name": "Soviet Union", "country": "RU", "year": 1991, "value": 10},
        {"name": "Germany", "country": "DE", "year": 2000, "value": 5},
    ]
    print(dumps(sample, sort_by="year"))
