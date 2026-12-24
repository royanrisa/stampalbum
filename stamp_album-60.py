# === Stage 60: Индексы по полям ===
# Project: StampAlbum
from collections import defaultdict


class FieldIndex:
    def __init__(self):
        self._names = defaultdict(list)
        self._countries = defaultdict(list)

    def add(self, stamp):
        self._names[stamp.name].append(stamp)
        self._countries[stamp.country].append(stamp)

    def clear(self):
        self._names.clear()
        self._countries.clear()

    def by_name(self, name):
        return list(self._names.get(name, ()))

    def by_country(self, country):
        return list(self._countries.get(country, ()))


def build_index(stamps):
    index = FieldIndex()
    for stamp in stamps:
        index.add(stamp)
    return index


def lookup_by_name(index, name):
    return index.by_name(name)


def lookup_by_country(index, country):
    return index.by_country(country)
