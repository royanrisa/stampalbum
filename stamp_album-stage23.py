# === Stage 23: Полнота серий ===
# Project: StampAlbum
from collections import defaultdict


def percentage_collected(stamps, series_names):
    """Return a dict mapping each series name to its collection percentage.

    Each entry in ``stamps`` is a stamp record whose fourth element is the
    series name it belongs to. The percentage is computed as the number of
    collected stamps for a series divided by the total number of stamps
    available in that series, expressed in whole numbers.
    """
    collected = defaultdict(int)
    total = defaultdict(int)
    for stamp in stamps:
        series = stamp[3]
        total[series] += 1
        collected[series] += 1
    return {series: (collected[series] / total[series] * 100) for series in series_names}


if __name__ == "__main__":
    stamps = [
        ("Russia", "2020", "10", "Space"),
        ("Russia", "2021", "15", "Space"),
        ("France", "2019", "20", "Animals"),
        ("France", "2020", "25", "Animals"),
        ("France", "2021", "30", "Animals"),
        ("Japan", "2020", "5", "Art"),
        ("Japan", "2021", "10", "Art"),
    ]
    series_names = ["Space", "Animals", "Art"]
    print(percentage_collected(stamps, series_names))
