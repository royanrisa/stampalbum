# === Stage 51: Пошаговый ввод ===
# Project: StampAlbum
from typing import Optional, Callable


def _read_int(prompt: str, low: int, high: int) -> int:
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("Please enter a number.")
            continue
        try:
            value = int(raw)
        except ValueError:
            print(f"Enter an integer between {low} and {high}.")
            continue
        if low <= value <= high:
            return value
        print(f"Value must be between {low} and {high}.")


def _read_float(prompt: str, low: float, high: float) -> float:
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("Please enter a number.")
            continue
        try:
            value = float(raw)
        except ValueError:
            print(f"Enter a number between {low} and {high}.")
            continue
        if low <= value <= high:
            return value
        print(f"Value must be between {low} and {high}.")


def _read_choice(prompt: str, options: tuple) -> str:
    while True:
        choice = input(prompt).strip().lower()
        if choice in options:
            return choice
        print(f"Choose one of: {', '.join(options)}.")


def ask_yes_no(prompt: str) -> bool:
    response = _read_choice(prompt, ("y", "n"))
    return response == "y"


def prompt_country() -> str:
    return input("Country: ").strip()


def prompt_year() -> int:
    return _read_int("Year: ", 1, 9999)


def prompt_value() -> float:
    return _read_float("Face value: ", 0.0, 1000000.0)


def prompt_name() -> str:
    while True:
        name = input("Stamp name: ").strip()
        if name:
            return name
        print("Stamp name cannot be empty.")


def prompt_series() -> str:
    return input("Series (optional): ").strip()


def prompt_country_from_name(name: str) -> str:
    country = input(f"Country of '{name}'? ").strip()
    if not country:
        print("Country cannot be empty.")
        return prompt_country_from_name(name)
    return country


def prompt_year_from_name(name: str) -> int:
    year = _read_int(f"Year of '{name}'? ", 1, 9999)
    return year


def prompt_value_from_name(name: str) -> float:
    value = _read_float(f"Face value of '{name}'? ", 0.0, 1000000.0)
    return value


def confirm_record(name: str) -> bool:
    return ask_yes_no(f"Save stamp '{name}'? ")


def prompt_duplicate(name: str) -> bool:
    return ask_yes_no(f"'{name}' already exists. Update it? ")


def prompt_exchange(name: str) -> Optional[str]:
    if not confirm_record(name):
        return None
    country = prompt_country_from_name(name)
    year = prompt_year_from_name(name)
    value = prompt_value_from_name(name)
    series = prompt_series()
    print("Record saved.")
    return country, year, value, series
