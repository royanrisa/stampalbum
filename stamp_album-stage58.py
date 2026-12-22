# === Stage 58: Замеры производительности ===
# Project: StampAlbum
import time
from collections import Counter


def build_demo_records(n=1000):
    countries = ["Russia", "USA", "France", "Germany", "Japan", "UK", "Italy", "Canada"]
    years = [1840, 1850, 1860, 1870, 1900, 1950, 2000, 2010]
    names = ["Definitive", "Commemorative", "Souvenir", "Airmail", "Birthday"]
    values = [1, 5, 10, 20, 50]
    records = []
    for i in range(n):
        records.append(
            {
                "name": names[i % len(names)],
                "country": countries[i % len(countries)],
                "year": years[i % len(years)],
                "value": values[i % len(values)],
            }
        )
    return records


def time_linear_search(records, target_name):
    start = time.perf_counter()
    found = False
    for record in records:
        if record["name"] == target_name:
            found = True
            break
    elapsed = time.perf_counter() - start
    return found, elapsed


def time_counter_lookup(records, target_name):
    counter = Counter(r["name"] for r in records)
    start = time.perf_counter()
    count = counter[target_name]
    elapsed = time.perf_counter() - start
    return count, elapsed


def time_sorted_search(records, target_name):
    sorted_records = sorted(records, key=lambda r: r["name"])
    start = time.perf_counter()
    found = False
    for record in sorted_records:
        if record["name"] == target_name:
            found = True
            break
    elapsed = time.perf_counter() - start
    return found, elapsed


def time_group_by_country(records):
    start = time.perf_counter()
    grouped = {}
    for record in records:
        grouped.setdefault(record["country"], []).append(record)
    elapsed = time.perf_counter() - start
    return grouped, elapsed


def main():
    records = build_demo_records(1000)
    target_name = "Commemorative"

    found, t_linear = time_linear_search(records, target_name)
    count, t_counter = time_counter_lookup(records, target_name)
    found_sorted, t_sorted = time_sorted_search(records, target_name)
    grouped, t_group = time_group_by_country(records)

    print(f"Linear search: found={found}, time={t_linear:.6f}s")
    print(f"Counter lookup: count={count}, time={t_counter:.6f}s")
    print(f"Sorted search: found={found_sorted}, time={t_sorted:.6f}s")
    print(f"Group by country: time={t_group:.6f}s, groups={len(grouped)}")


if __name__ == "__main__":
    main()
