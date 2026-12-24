# === Stage 59: Кэш отчётов ===
# Project: StampAlbum
from __future__ import annotations

import hashlib
import json
import os
import threading
import time
from collections.abc import Callable, Hashable
from pathlib import Path
from typing import Generic, TypeVar

T = TypeVar("T")
K = TypeVar("K")


class StampCache(Generic[K, T]):
    """A cache for expensive report computations with invalidation.

    Entries are keyed by a hash of the input data (the current state of the
    album). Whenever stamps are added, removed or modified, the caller updates
    the cache with the new signature. Stale entries are discarded automatically.
    Optional JSON persistence keeps previously computed reports on disk.
    """

    def __init__(
        self,
        path: Path | None = None,
        max_entries: int = 64,
        ttl_seconds: float = 0.0,
    ) -> None:
        self._store: dict[Hashable, tuple[float, T]] = {}
        self._path = Path(path) if path is not None else None
        self._max_entries = max_entries
        self._ttl = ttl_seconds
        self._lock = threading.RLock()
        self._size = 0

    def _signature(self, key: Hashable, data: Hashable) -> Hashable:
        payload = f"{key}:{data}".encode("utf-8")
        digest = hashlib.sha256(payload).hexdigest()
        return (key, digest)

    def get(self, key: Hashable, data: Hashable) -> T | None:
        with self._lock:
            signature = self._signature(key, data)
            if signature in self._store:
                stored_at, value = self._store[signature]
                if self._ttl <= 0 or (time.monotonic() - stored_at) < self._ttl:
                    self._prune()
                    return value
            return None

    def set(self, key: Hashable, data: Hashable, value: T) -> None:
        with self._lock:
            signature = self._signature(key, data)
            self._store.pop(signature, None)
            self._store[signature] = (time.monotonic(), value)
            self._evict()
            self._persist()

    def invalidate(self, key: Hashable) -> None:
        with self._lock:
            prefix = (key,)
            expired = [sig for sig in self._store if sig[0] == prefix]
            for sig in expired:
                del self._store[sig]
                self._size -= 1
            self._persist()

    def clear(self) -> None:
        with self._lock:
            self._store.clear()
            self._size = 0
            self._persist()

    def __len__(self) -> int:
        with self._lock:
            self._prune()
            return self._size

    def _prune(self) -> None:
        if self._ttl <= 0:
            return
        now = time.monotonic()
        stale = [sig for sig, (_, value) in self._store.items() if now - value[0] >= self._ttl]
        for sig in stale:
            del self._store[sig]
            self._size -= 1

    def _evict(self) -> None:
        while self._size > self._max_entries:
            oldest = min(self._store.items(), key=lambda item: item[1][0])
            del self._store[oldest[0]]
            self._size -= 1

    def _persist(self) -> None:
        if self._path is None:
            return
        try:
            with self._lock:
                snapshot = json.dumps(
                    {sig: value for sig, (ts, value) in self._store.items()},
                    default=str,
                    indent=2,
                ).encode("utf-8")
            self._path.write_bytes(snapshot)
        except OSError:
            pass


def compute_report(
    key: Hashable,
    data: Hashable,
    factory: Callable[[Hashable], T],
    cache: StampCache[K, T] | None = None,
) -> T:
    """Return a cached report, recomputing only when the data changes."""
    if cache is None:
        return factory(data)
    cached = cache.get(key, data)
    if cached is not None:
        return cached
    value = factory(data)
    cache.set(key, data, value)
    return value
