# === Stage 49: Алиасы команд ===
# Project: StampAlbum
"""StampAlbum command aliases and user abbreviations."""

from collections import defaultdict


class CommandAlias:
    """Maps short command names to their canonical verb."""

    def __init__(self, aliases):
        self._map = {alias.lower(): name for alias, name in aliases.items()}

    def __contains__(self, key):
        return key.lower() in self._map

    def resolve(self, key):
        return self._map[key.lower()]


BUILTIN_COMMANDS = CommandAlias({
    "add": "add",
    "new": "add",
    "create": "add",
    "show": "show",
    "list": "show",
    "ls": "show",
    "find": "find",
    "search": "find",
    "del": "remove",
    "delete": "remove",
    "rm": "remove",
    "edit": "edit",
    "swap": "swap",
    "exchange": "swap",
    "trade": "swap",
    "cat": "catalog",
    "catalog": "catalog",
})


class UserAbbreviation:
    """Stores user-defined aliases for stamp catalog numbers."""

    def __init__(self, storage=None):
        self._storage = storage

    def register(self, short, stamp_id):
        if self._storage is not None:
            self._storage[short] = stamp_id

    def resolve(self, token):
        return self._storage.get(token)


USER_ALIASES = {}


def load_user_abbreviations(path):
    """Load user abbreviations from a simple key=value file."""
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                short, stamp_id = line.split("=", 1)
                USER_ALIASES[short.strip()] = stamp_id.strip()


def resolve_catalog(token):
    """Return the real stamp id for a token, or the token itself."""
    return USER_ALIASES.get(token, token)


def command_resolver():
    """Return a function that maps user input to canonical commands."""
    alias = BUILTIN_COMMANDS
    return alias.resolve
