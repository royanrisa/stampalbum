# === Stage 67: Версия и список изменений ===
# Project: StampAlbum
"""StampAlbum version information and changelog.

Holds the project version, a structured changelog, and a helper to
print the current version together with the latest entries.
"""

VERSION = "1.0.0"

CHANGELOG = [
    {
        "version": "1.0.0",
        "date": "2024-05-01",
        "notes": [
            "Initial release of StampAlbum.",
            "Added Stamp entity with name, country, year, and value.",
            "Added Exchange entity for trading between collectors.",
        ],
    },
    {
        "version": "1.1.0",
        "date": "2024-06-15",
        "notes": [
            "Added catalog-number support for stamps.",
            "Added country, year, and series browsing.",
        ],
    },
    {
        "version": "1.2.0",
        "date": "2024-08-20",
        "notes": [
            "Refactored code into small independent modules.",
            "Added exchange matching between collectors.",
        ],
    },
]


def print_version_and_changelog(limit=3):
    """Print the current version and the most recent changelog entries.

    Args:
        limit: Maximum number of changelog entries to display.

    Returns:
        A formatted string describing the version and changelog.
    """
    lines = [f"StampAlbum version: {VERSION}"]
    lines.append("")
    for entry in CHANGELOG[-limit:]:
        lines.append(f"  {entry['version']} ({entry['date']})")
        for note in entry["notes"]:
            lines.append(f"    - {note}")
    return "\n".join(lines)


if __name__ == "__main__":
    print(print_version_and_changelog())
