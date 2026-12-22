# === Stage 55: Тесты запросов ===
# Project: StampAlbum
from typing import Callable, Iterable, List, Optional


def filter_stamps(stamps: Iterable[dict],
                  country: Optional[str] = None,
                  year: Optional[int] = None,
                  denomination: Optional[float] = None) -> List[dict]:
    result = []
    for stamp in stamps:
        if country is not None and stamp.get("country") != country:
            continue
        if year is not None and stamp.get("year") != year:
            continue
        if denomination is not None and stamp.get("denomination") != denomination:
            continue
        result.append(stamp)
    return result


def sort_stamps(stamps: List[dict],
                key: str = "year",
                reverse: bool = False) -> List[dict]:
    return sorted(stamps, key=lambda s: s.get(key, ""), reverse=reverse)


def search_stamps(stamps: Iterable[dict], needle: str,
                  fields: Optional[Iterable[str]] = None) -> List[dict]:
    needle = needle.lower()
    if fields is None:
        fields = ("name", "country")
    matched = []
    for stamp in stamps:
        for field in fields:
            if needle in str(stamp.get(field, "")).lower():
                matched.append(stamp)
                break
    return matched
