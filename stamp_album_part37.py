# === Stage 37: Восстановление из копии ===
# Project: StampAlbum
import os
import json
import copy


def load_backup(path):
    """Load a JSON backup file and validate its structure."""
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    validate(data)
    return data


def validate(data):
    """Check that the loaded backup matches the expected structure."""
    if not isinstance(data, dict):
        raise ValueError("Backup root is not an object")
    if "stamps" not in data or "exchanges" not in data:
        raise ValueError("Missing required top-level keys")
    stamps = data["stamps"]
    exchanges = data["exchanges"]
    if not isinstance(stamps, list):
        raise ValueError("'stamps' must be a list")
    if not isinstance(exchanges, list):
        raise ValueError("'exchanges' must be a list")
    for stamp in stamps:
        if not isinstance(stamp, dict):
            raise ValueError("Each stamp must be an object")
        for field in ("name", "country", "year", "denomination"):
            if field not in stamp:
                raise ValueError("Stamp missing field '%s'" % field)
    for exchange in exchanges:
        if not isinstance(exchange, dict):
            raise ValueError("Each exchange must be an object")
        if "stamp" not in exchange or "partner" not in exchange:
            raise ValueError("Exchange missing 'stamp' or 'partner'")


def restore_from_backup(path):
    """Restore album state from a validated backup file."""
    data = load_backup(path)
    stamps = [copy.deepcopy(s) for s in data["stamps"]]
    exchanges = [copy.deepcopy(e) for e in data["exchanges"]]
    return {"stamps": stamps, "exchanges": exchanges}


def backup_to_file(album, path):
    """Write album state to a JSON backup file."""
    payload = {"stamps": album["stamps"], "exchanges": album["exchanges"]}
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)


def has_backup(path):
    """Return True if a backup file exists at the given path."""
    return os.path.isfile(path)
