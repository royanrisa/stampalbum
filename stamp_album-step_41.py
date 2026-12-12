# === Stage 41: Настройки приложения ===
# Project: StampAlbum
"""StampAlbum application settings module.

Stores the application configuration in a dictionary with validation
of values and sensible defaults. Built entirely on the standard library.
"""

DEFAULT_SETTINGS = {
    "album_title": "My Stamp Collection",
    "language": "en",
    "currency": "USD",
    "max_stamps_per_page": 50,
    "theme": "classic",
    "exchange_enabled": True,
    "default_country": "",
    "default_year": 1900,
    "default_denomination": 1.0,
    "sort_by": "country",
    "sort_order": "ascending",
    "allow_duplicates": False,
    "log_level": "INFO",
    "max_log_size": 1_000_000,
    "backup_enabled": False,
}

VALID_LANGUAGES = {"en", "ru", "de", "fr"}
VALID_CURRENCIES = {"USD", "EUR", "RUB", "GBP"}
VALID_THEMES = {"classic", "modern", "minimal"}
VALID_SORT_FIELDS = {"country", "year", "series", "denomination", "name"}
VALID_SORT_ORDERS = {"ascending", "descending"}
VALID_LOG_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}


def _validate_language(value):
    return value if value in VALID_LANGUAGES else DEFAULT_SETTINGS["language"]


def _validate_currency(value):
    return value if value in VALID_CURRENCIES else DEFAULT_SETTINGS["currency"]


def _validate_theme(value):
    return value if value in VALID_THEMES else DEFAULT_SETTINGS["theme"]


def _validate_sort_field(value):
    return value if value in VALID_SORT_FIELDS else DEFAULT_SETTINGS["sort_by"]


def _validate_sort_order(value):
    return value if value in VALID_SORT_ORDERS else DEFAULT_SETTINGS["sort_order"]


def _validate_log_level(value):
    return value if value in VALID_LOG_LEVELS else DEFAULT_SETTINGS["log_level"]


def _build_settings(source):
    """Build a validated settings dictionary from a source mapping.

    Missing keys fall back to defaults, invalid values fall back to defaults,
    and valid values are used as-is.
    """
    if not isinstance(source, dict):
        return dict(DEFAULT_SETTINGS)

    result = {}
    for key, default in DEFAULT_SETTINGS.items():
        if key not in source:
            result[key] = default
            continue

        value = source[key]
        if key == "language":
            result[key] = _validate_language(value)
        elif key == "currency":
            result[key] = _validate_currency(value)
        elif key == "theme":
            result[key] = _validate_theme(value)
        elif key == "sort_by":
            result[key] = _validate_sort_field(value)
        elif key == "sort_order":
            result[key] = _validate_sort_order(value)
        elif key == "log_level":
            result[key] = _validate_log_level(value)
        else:
            result[key] = value

    return result


def get_settings(overrides=None):
    """Return the current settings merged with optional overrides."""
    if not isinstance(overrides, dict):
        overrides = {}
    return _build_settings(overrides)


def validate_settings(settings):
    """Return True if all values in the settings dictionary are valid."""
    if not isinstance(settings, dict):
        return False

    for key in DEFAULT_SETTINGS:
        if key not in settings:
            return False

    if settings["language"] not in VALID_LANGUAGES:
        return False
    if settings["currency"] not in VALID_CURRENCIES:
        return False
    if settings["theme"] not in VALID_THEMES:
        return False
    if settings["sort_by"] not in VALID_SORT_FIELDS:
        return False
    if settings["sort_order"] not in VALID_SORT_ORDERS:
        return False
    if settings["log_level"] not in VALID_LOG_LEVELS:
        return False

    return True


def reset_settings():
    """Reset the settings dictionary to its default values."""
    return dict(DEFAULT_SETTINGS)
