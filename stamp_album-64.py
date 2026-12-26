# === Stage 64: Вспомогательные функции ===
# Project: StampAlbum
def format_stamp(stamp):
    return (
        f"Name: {stamp.name} | Country: {stamp.country} | "
        f"Year: {stamp.year} | Value: {stamp.value}"
    )


def format_exchange(exchange):
    return (
        f"From: {exchange.from_country} | To: {exchange.to_country} | "
        f"Year: {exchange.year} | Type: {exchange.exchange_type}"
    )


def find_stamp_by_country(stamps, country):
    return [stamp for stamp in stamps if stamp.country == country]


def find_stamp_by_year(stamps, year):
    return [stamp for stamp in stamps if stamp.year == year]


def find_exchange_by_type(exchanges, exchange_type):
    return [exchange for exchange in exchanges if exchange.exchange_type == exchange_type]


def find_exchange_by_country_pair(exchanges, from_country, to_country):
    return [
        exchange
        for exchange in exchanges
        if exchange.from_country == from_country and exchange.to_country == to_country
    ]


def get_stamp_value(stamp):
    return stamp.value


def get_exchange_from_country(exchange):
    return exchange.from_country


def get_exchange_to_country(exchange):
    return exchange.to_country


def get_exchange_year(exchange):
    return exchange.year
