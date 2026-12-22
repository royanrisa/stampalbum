# === Stage 57: Проверки на случайных данных ===
# Project: StampAlbum
import random

STAMP_FIELDS = ["name", "country", "year", "denomination"]


def generate_random_stamps(count, seed):
    random.seed(seed)
    countries = ["Russia", "USA", "Germany", "France", "Japan", "China"]
    series = ["Definitive", "Commemorative", "Souvenir", "Artistic", "Postal"]
    stamps = []
    for _ in range(count):
        stamp = {
            "name": random.choice(series),
            "country": random.choice(countries),
            "year": random.randint(1990, 2023),
            "denomination": str(round(random.uniform(0.5, 5.0), 2)),
        }
        stamps.append(stamp)
    return stamps


def generate_random_exchanges(stamps, seed):
    random.seed(seed)
    exchanges = []
    for stamp in stamps:
        exchanges.append({
            "name": stamp["name"],
            "country": stamp["country"],
            "year": stamp["year"],
            "denomination": stamp["denomination"],
            "partner": random.choice(["Museum", "Club", "Dealer", "Collector", "Fair"]),
            "date": str(random.randint(2020, 2024)) + "-" +
                      str(random.randint(1, 12)).zfill(2) + "-" +
                      str(random.randint(1, 28)).zfill(2),
        })
    return exchanges


def validate_random_data(stamps, exchanges):
    if not stamps:
        return False
    if not exchanges:
        return False
    for stamp in stamps:
        if not stamp["name"] or not stamp["country"]:
            return False
        if not stamp["year"] or not stamp["denomination"]:
            return False
    for exchange in exchanges:
        if not exchange["name"] or not exchange["partner"]:
            return False
        if not exchange["date"]:
            return False
    return True


def check_random_data(stamps, exchanges, seed, count):
    random_data = generate_random_stamps(count, seed)
    random_exchanges = generate_random_exchanges(random_data, seed)
    is_valid = validate_random_data(random_data, random_exchanges)
    print("Generated", len(random_data), "stamps and", len(random_exchanges), "exchanges")
    print("Seed:", seed)
    print("Validation result:", "PASS" if is_valid else "FAIL")
    return is_valid


if __name__ == "__main__":
    check_random_data(generate_random_stamps(50, 42), generate_random_exchanges(
        generate_random_stamps(50, 42), 42), 42, 50)
