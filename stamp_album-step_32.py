# === Stage 32: Сериализация ===
# Project: StampAlbum
import json
from collections.abc import Mapping

STAMP_ALBUM_FORMAT_VERSION = 1


def serialize_stamp(stamp: Mapping[str, object]) -> dict:
    return {
        "format_version": STAMP_ALBUM_FORMAT_VERSION,
        "stamp": {
            "name": str(stamp.get("name")),
            "country": str(stamp.get("country")),
            "year": int(stamp.get("year")),
            "denomination": str(stamp.get("denomination")),
        },
    }


def serialize_swap(swap: Mapping[str, object]) -> dict:
    return {
        "format_version": STAMP_ALBUM_FORMAT_VERSION,
        "swap": {
            "given_from": str(swap.get("given_from")),
            "given_to": str(swap.get("given_to")),
            "received_from": str(swap.get("received_from")),
            "received_to": str(swap.get("received_to")),
        },
    }


def deserialize_stamp(data: Mapping[str, object]) -> dict:
    if not isinstance(data, Mapping):
        raise ValueError("stamp data must be a mapping")
    if data.get("format_version") != STAMP_ALBUM_FORMAT_VERSION:
        raise ValueError(
            f"unsupported format version: {data.get('format_version')}"
        )
    stamp = data["stamp"]
    if not isinstance(stamp, Mapping):
        raise ValueError("stamp payload must be a mapping")
    return {
        "name": stamp.get("name"),
        "country": stamp.get("country"),
        "year": int(stamp.get("year")),
        "denomination": stamp.get("denomination"),
    }


def deserialize_swap(data: Mapping[str, object]) -> dict:
    if not isinstance(data, Mapping):
        raise ValueError("swap data must be a mapping")
    if data.get("format_version") != STAMP_ALBUM_FORMAT_VERSION:
        raise ValueError(
            f"unsupported format version: {data.get('format_version')}"
        )
    swap = data["swap"]
    if not isinstance(swap, Mapping):
        raise ValueError("swap payload must be a mapping")
    return {
        "given_from": swap.get("given_from"),
        "given_to": swap.get("given_to"),
        "received_from": swap.get("received_from"),
        "received_to": swap.get("received_to"),
    }
