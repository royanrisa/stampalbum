# === Stage 65: Демонстрационный сценарий ===
# Project: StampAlbum
import os
import sys

# StampAlbum — учебный проект по коллекционированию почтовых марок.
# Этот модуль демонстрирует основной сценарий работы с «марка» и «обмен».


class Stamp:
    def __init__(self, name, country, year, value):
        self.name = name
        self.country = country
        self.year = year
        self.value = value

    def show(self):
        print(f"Stamp: {self.name} | {self.country} | {self.year} | {self.value}")


class Exchange:
    def __init__(self):
        self.swaps = []

    def add(self, stamp, friend):
        self.swaps.append((stamp, friend))

    def show(self):
        for stamp, friend in self.swaps:
            print(f"Exchange: {stamp.name} <-> {friend}")


def demo():
    stamps = [
        Stamp("Lion", "United Kingdom", 1840, 1),
        Stamp("Eagle", "United States", 1847, 5),
        Stamp("Peacock", "India", 1854, 3),
    ]

    exchanges = Exchange()
    exchanges.add(stamps[0], "Alice")
    exchanges.add(stamps[1], "Bob")
    exchanges.add(stamps[2], "Carol")

    print("=== Stamp Album ===")
    for stamp in stamps:
        stamp.show()

    print("\n=== Exchanges ===")
    exchanges.show()


if __name__ == "__main__":
    demo()
    print("\nDemo finished.")
