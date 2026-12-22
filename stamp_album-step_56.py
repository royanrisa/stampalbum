# === Stage 56: Тесты импорта и экспорта ===
# Project: StampAlbum
import csv
import io
import json
from collections import defaultdict


def export_stamps_to_json(stamps):
    payload = {
        "stamps": [
            {
                "name": s["name"],
                "country": s["country"],
                "year": int(s["year"]),
                "value": float(s["value"]),
            }
            for s in stamps
        ]
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)


def export_stamps_to_csv(stamps):
    if not stamps:
        return ""
    columns = ["name", "country", "year", "value"]
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=columns, extrasaction="ignore")
    writer.writeheader()
    for s in stamps:
        writer.writerow(s)
    return buffer.getvalue()


def import_stamps_from_json(text):
    data = json.loads(text)
    return [
        {
            "name": row["name"],
            "country": row["country"],
            "year": str(row["year"]),
            "value": str(row["value"]),
        }
        for row in data["stamps"]
    ]


def import_stamps_from_csv(text):
    text = text.strip()
    if not text:
        return []
    reader = csv.DictReader(io.StringIO(text))
    result = []
    for row in reader:
        result.append(
            {
                "name": row["name"],
                "country": row["country"],
                "year": row["year"],
                "value": row["value"],
            }
        )
    return result


def export_stamps_by_country(stamps):
    groups = defaultdict(list)
    for s in stamps:
        groups[s["country"]].append(s)
    return {country: stamps for country, stamps in sorted(groups.items())}


def export_stamps_by_year(stamps):
    groups = defaultdict(list)
    for s in stamps:
        groups[s["year"]].append(s)
    return {str(year): stamps for year, stamps in sorted(groups.items())}


def export_stamps_by_name(stamps):
    return {s["name"]: s for s in stamps}


def export_stamps_by_value(stamps):
    return {str(s["value"]): s for s in stamps}
