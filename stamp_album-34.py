# === Stage 34: Импорт из JSON ===
# Project: StampAlbum
import json
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional


@dataclass
class Stamp:
    name: str
    country: str
    year: int
    value: float
    catalog_number: Optional[str] = None


@dataclass
class Exchange:
    sender: str
    receiver: str
    stamp_name: str
    note: str = ""


class StampImporter:
    def __init__(self):
        self.records: List[Stamp] = []
        self.exchanges: List[Exchange] = []
        self.accepted = 0
        self.rejected = 0
        self.rejections = []

    def _validate_stamp(self, data):
        if not isinstance(data, dict):
            return False, "record must be a dict"
        required = ["name", "country", "year", "value"]
        for field in required:
            if field not in data:
                return False, f"missing field '{field}'"
        if not isinstance(data["year"], int):
            return False, "field 'year' must be an integer"
        if not isinstance(data["value"], (int, float)):
            return False, "field 'value' must be a number"
        if not data["name"].strip():
            return False, "field 'name' must not be empty"
        if not data["country"].strip():
            return False, "field 'country' must not be empty"
        return True, None

    def _validate_exchange(self, data):
        if not isinstance(data, dict):
            return False, "record must be a dict"
        required = ["sender", "receiver", "stamp_name"]
        for field in required:
            if field not in data:
                return False, f"missing field '{field}'"
        if not isinstance(data["sender"], str) or not data["sender"].strip():
            return False, "field 'sender' must be a non-empty string"
        if not isinstance(data["receiver"], str) or not data["receiver"].strip():
            return False, "field 'receiver' must be a non-empty string"
        return True, None

    def _process_record(self, record):
        if "stamp" in record:
            ok, error = self._validate_stamp(record["stamp"])
            if not ok:
                self.rejected += 1
                self.rejections.append({"type": "stamp", "error": error})
                return
            stamp = Stamp(
                name=record["stamp"]["name"].strip(),
                country=record["stamp"]["country"].strip(),
                year=record["stamp"]["year"],
                value=float(record["stamp"]["value"]),
                catalog_number=record["stamp"].get("catalog_number"),
            )
            self.records.append(stamp)
            self.accepted += 1
        elif "exchange" in record:
            ok, error = self._validate_exchange(record["exchange"])
            if not ok:
                self.rejected += 1
                self.rejections.append({"type": "exchange", "error": error})
                return
            exchange = Exchange(
                sender=record["exchange"]["sender"].strip(),
                receiver=record["exchange"]["receiver"].strip(),
                stamp_name=record["exchange"]["stamp_name"].strip(),
                note=record["exchange"].get("note", ""),
            )
            self.exchanges.append(exchange)
            self.accepted += 1
        else:
            self.rejected += 1
            self.rejections.append({"type": "unknown", "error": "unknown record type"})

    def import_json_string(self, json_string):
        try:
            data = json.loads(json_string)
        except json.JSONDecodeError as exc:
            self.rejected += 1
            self.rejections.append({"type": "json", "error": str(exc)})
            return self.report()

        if not isinstance(data, list):
            self.rejected += 1
            self.rejections.append({"type": "format", "error": "expected a list of records"})
            return self.report()

        for index, record in enumerate(data):
            self._process_record(record)

        return self.report()

    def report(self):
        return {
            "total": self.accepted + self.rejected,
            "accepted": self.accepted,
            "rejected": self.rejected,
            "rejections": self.rejections,
        }


def parse_stamps_from_json(json_string):
    importer = StampImporter()
    importer.import_json_string(json_string)
    return importer.records, importer.report()


def parse_exchanges_from_json(json_string):
    importer = StampImporter()
    importer.import_json_string(json_string)
    return importer.exchanges, importer.report()
