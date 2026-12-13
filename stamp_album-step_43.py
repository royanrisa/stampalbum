# === Stage 43: Настройки из окружения ===
# Project: StampAlbum
import os
from typing import Any, Dict, Optional


PROJECT_PREFIX = "STAMPALBUM_"


class StampAlbumConfig:
    """Load StampAlbum settings from environment variables."""

    def __init__(self, namespace: str = "STAMPALBUM") -> None:
        self._namespace = namespace

    def _key(self, name: str) -> str:
        return f"{self._namespace}_{name.upper()}"

    def get(self, name: str, default: Any = None) -> Any:
        return os.environ.get(self._key(name), default)

    def get_int(self, name: str, default: int = 0) -> int:
        raw = self.get(name)
        if raw is None:
            return default
        try:
            return int(str(raw).strip())
        except ValueError:
            return default

    def get_float(self, name: str, default: float = 0.0) -> float:
        raw = self.get(name)
        if raw is None:
            return default
        try:
            return float(str(raw).strip())
        except ValueError:
            return default

    def get_bool(self, name: str, default: bool = False) -> bool:
        raw = self.get(name)
        if raw is None:
            return default
        return str(raw).strip().lower() in {"1", "true", "yes", "on"}

    def get_str(self, name: str, default: Optional[str] = None) -> Optional[str]:
        raw = self.get(name)
        if raw is None:
            return default
        return str(raw).strip()

    def get_dict(self, name: str, default: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        raw = self.get(name)
        if raw is None:
            return dict(default) if default else {}
        try:
            return {str(k): v for k, v in eval(raw).items()}
        except Exception:
            return dict(default) if default else {}

    def as_dict(self) -> Dict[str, Any]:
        return {
            "album_dir": self.get_str("ALBUM_DIR"),
            "default_country": self.get_str("DEFAULT_COUNTRY"),
            "max_cache_size": self.get_int("MAX_CACHE_SIZE", 1000),
            "enable_exchange": self.get_bool("ENABLE_EXCHANGE", False),
            "currency": self.get_str("CURRENCY", "USD"),
            "catalog_prefix": self.get_str("CATALOG_PREFIX"),
        }
