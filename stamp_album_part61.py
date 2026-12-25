# === Stage 61: Генератор демо-данных ===
# Project: StampAlbum
import random
import string


def _random_word(length=8):
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


def _country_names():
    return [
        "United Kingdom", "Germany", "France", "Italy", "Spain",
        "Portugal", "Netherlands", "Belgium", "Switzerland", "Austria",
        "Poland", "Czech Republic", "Hungary", "Romania", "Greece",
        "Turkey", "Russia", "Ukraine", "Sweden", "Norway",
        "Denmark", "Finland", "Ireland", "Canada", "United States",
        "Brazil", "Argentina", "Mexico", "Chile", "Japan", "China",
        "India", "Australia", "South Africa", "Egypt", "Morocco",
    ]


def _series_names():
    prefixes = ["Definitive", "Commemorative", "Anniversary", "Cultural",
                "Historical", "Nature", "Artistic", "Sports", "Religious",
                "Political", "Geographical", "Scientific", "Literary",
                "Musical", "Culinary", "Botanical", "Zoological", "Aviation",
                "Maritime", "Astronomical"]
    suffixes = ["Series", "Set", "Collection", "Issue", "Portfolio"]
    names = set()
    while len(names) < 60:
        names.add(f"{random.choice(prefixes)} {random.choice(suffixes)} {random.randint(1, 999)}")
    return list(names)


def _year_range():
    return random.randint(1840, 2023)


def _denominations():
    values = [0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0,
              20.0, 50.0, 100.0, 500.0]
    return random.choice(values)


def generate_stamps(count=2000, seed=42):
    random.seed(seed)
    countries = _country_names()
    series = _series_names()
    stamps = []
    for _ in range(count):
        country = random.choice(countries)
        series_name = random.choice(series)
        year = _year_range()
        if year < 1900:
            name = f"{_random_word()}#{random.randint(1, 99)}"
        else:
            name = f"{_random_word()} {_random_word(3).title()}"
        value = _denominations()
        stamps.append({
            "name": name,
            "country": country,
            "year": year,
            "value": value,
            "series": series_name,
        })
    return stamps


def generate_exchanges(count=500, seed=101):
    random.seed(seed)
    countries = _country_names()
    exchanges = []
    for _ in range(count):
        country = random.choice(countries)
        year = _year_range()
        exchanges.append({
            "country": country,
            "year": year,
            "offered": random.randint(5, 200),
            "received": random.randint(0, 150),
            "catalog_numbers": [f"{random.randint(1000, 9999)}" for _ in range(random.randint(1, 15))],
        })
    return exchanges
