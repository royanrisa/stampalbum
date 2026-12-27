# === Stage 66: Самопроверка ===
# Project: StampAlbum
def self_check(stamps, swaps):
    """Return a list of diagnostic messages about the stamp album state."""
    countries = set()
    years = set()
    series = set()
    catalog_numbers = set()
    for stamp in stamps:
        countries.add(stamp["country"])
        years.add(stamp["year"])
        series.add(stamp["series"])
        catalog_numbers.add(stamp["catalog_number"])

    swapped_in = set()
    for swap in swaps:
        swapped_in.add(swap["from_catalog"])
        swapped_in.add(swap["to_catalog"])

    problems = []
    if len(countries) == 0:
        problems.append("WARNING: no stamps are recorded in the album.")
    if len(countries) > 100:
        problems.append("WARNING: more than 100 countries are tracked.")
    if len(years) == 0:
        problems.append("WARNING: no stamp years are recorded.")
    if len(series) == 0:
        problems.append("WARNING: no stamp series are recorded.")
    if len(catalog_numbers) == 0:
        problems.append("WARNING: no catalog numbers are recorded.")
    if len(swapped_in) == 0:
        problems.append("INFO: no swaps have been performed yet.")

    return problems


def build_report(stamps, swaps):
    """Build a short readiness report for the stamp album."""
    problems = self_check(stamps, swaps)
    report_lines = []
    report_lines.append("StampAlbum readiness report")
    report_lines.append("=" * 30)
    report_lines.append(f"Total stamps: {len(stamps)}")
    report_lines.append(f"Total swaps: {len(swaps)}")
    report_lines.append(f"Distinct countries: {len(set(s['country'] for s in stamps))}")
    report_lines.append(f"Distinct years: {len(set(s['year'] for s in stamps))}")
    report_lines.append(f"Distinct series: {len(set(s['series'] for s in stamps))}")
    report_lines.append(f"Distinct catalog numbers: {len(set(s['catalog_number'] for s in stamps))}")
    report_lines.append("-" * 30)
    report_lines.append("Diagnostics:")
    for message in problems:
        report_lines.append(f"  - {message}")
    return "\n".join(report_lines)


def run_self_check(stamps, swaps):
    """Print the readiness report and return the list of problems."""
    report = build_report(stamps, swaps)
    print(report)
    return self_check(stamps, swaps)
