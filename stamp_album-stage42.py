# === Stage 42: Обменный фонд ===
# Project: StampAlbum
"""StampAlbum - Stage 42: suggest exchangeable duplicates.

This module finds duplicate stamps for which the collector can propose
an exchange.  A stamp belongs to a country, a year and a series.  Two
stamps are considered exchangeable when they share at least one of these
attributes but are not identical in all of them.
"""

from collections import defaultdict


def build_index(stamps):
    """Return a mapping attribute -> list of stamps sharing that attribute.

    Each stamp is a tuple (name, country, year, value).  The index groups
    stamps by country, by year and by series (name).  Stamps that share an
    attribute are candidates for being duplicates.
    """
    index = defaultdict(list)
    for stamp in stamps:
        name, country, year, value = stamp
        index["country"].append(stamp)
        index["year"].append(stamp)
        index["name"].append(stamp)
    return index


def is_duplicate(stamp_a, stamp_b):
    """Decide whether two stamps are duplicates worth exchanging.

    Duplicate means the stamps are not identical but share at least one
    attribute (country, year or series name).  Identical stamps are not
    offered as an exchange with themselves.
    """
    if stamp_a == stamp_b:
        return False
    for attribute in ("country", "year", "name"):
        if attribute in stamp_a and attribute in stamp_b:
            if stamp_a[attribute] == stamp_b[attribute]:
                return True
    return False


def find_exchanges(stamps):
    """Return a list of exchange proposals.

    Each proposal is a tuple (stamp_a, stamp_b) describing a pair of
    stamps that are duplicates.  The list is sorted for stable output and
    de-duplicated so every pair appears at most once.
    """
    pairs = set()
    for stamp_a in stamps:
        for stamp_b in stamps:
            if id(stamp_a) < id(stamp_b) and is_duplicate(stamp_a, stamp_b):
                pairs.add((stamp_a, stamp_b))
    return sorted(pairs, key=lambda pair: (pair[0], pair[1]))


def suggest_exchanges(stamps, max_per_stamp=5):
    """Return the most useful exchange proposals for each stamp.

    For every stamp we collect the duplicates it can be exchanged with and
    keep at most max_per_stamp proposals per stamp.  The result is a list
    of dicts, one per stamp, containing the stamp and its suggested
    partners.
    """
    proposals = find_exchanges(stamps)
    partners = defaultdict(list)
    for stamp_a, stamp_b in proposals:
        partners[stamp_a].append(stamp_b)
        partners[stamp_b].append(stamp_a)

    result = []
    for stamp in stamps:
        candidates = sorted(partners[stamp], key=lambda other: other)
        chosen = candidates[:max_per_stamp]
        result.append({"stamp": stamp, "suggested": chosen})
    return result


def format_report(suggestions):
    """Return a human readable text report of the suggestions."""
    lines = []
    for item in suggestions:
        stamp = item["stamp"]
        partners = item["suggested"]
        if not partners:
            lines.append(f"{stamp[0]} ({stamp[1]}, {stamp[2]}): no exchange")
            continue
        details = ", ".join(
            f"{partner[1]}({partner[2]})/{partner[3]}" for partner in partners
        )
        lines.append(f"{stamp[0]} ({stamp[1]}, {stamp[2]}, {stamp[3]}): {details}")
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        ("Rose", "France", 2001, 0.30),
        ("Lily", "France", 2005, 0.50),
        ("Rose", "France", 2001, 0.30),
        ("Tulip", "France", 2001, 0.30),
        ("Rose", "Italy", 2001, 0.30),
        ("Lily", "Germany", 2005, 0.50),
    ]
    report = format_report(suggest_exchanges(sample))
    print(report)
