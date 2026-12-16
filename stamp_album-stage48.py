# === Stage 48: Справка по командам ===
# Project: StampAlbum
HELP_TEXT = """
StampAlbum command reference
============================

help              Show this help text and return to the main menu.
add_stamp         Add a new stamp to the album.
list_stamps       List all stamps in the album.
show_stamp        Display details of a single stamp.
edit_stamp        Modify an existing stamp's fields.
delete_stamp      Remove a stamp from the album.
add_country       Register a new country.
list_countries    List all registered countries.
add_year          Register a new year.
list_years        List all registered years.
add_series        Register a new stamp series.
list_series       List all registered series.
add_trade         Record a stamp exchange between two users.
list_trades       List all recorded exchanges.
lookup_catalog    Search stamps by catalog number.
stats             Show album statistics.
quit              Exit StampAlbum.

Examples:
  add_stamp "Soviet Space Race" "USSR" 1964 20k
  add_country "Canada"
  add_year 1964
  add_series "Canadian Centennial"
  add_trade "Alice" "Bob" "Soviet Space Race"
  lookup_catalog "US-2"
  show_stamp 1
  list_stamps
  list_countries
  list_years
  list_series
  list_trades
  stats
  help
  quit
"""

def print_help():
    print(HELP_TEXT)


def parse_add_stamp(args):
    if len(args) != 5:
        raise ValueError("add_stamp expects: name country year value")
    return args[0], args[1], int(args[2]), args[3]


def parse_add_trade(args):
    if len(args) != 4:
        raise ValueError("add_trade expects: user_a user_b stamp_name")
    return args[0], args[1], args[2]


def parse_lookup_catalog(args):
    if len(args) != 1:
        raise ValueError("lookup_catalog expects: catalog_number")
    return args[0]


def parse_show_stamp(args):
    if len(args) != 1:
        raise ValueError("show_stamp expects: stamp_id")
    return int(args[0])


def parse_edit_stamp(args):
    if len(args) != 1:
        raise ValueError("edit_stamp expects: stamp_id")
    return int(args[0])


def parse_delete_stamp(args):
    if len(args) != 1:
        raise ValueError("delete_stamp expects: stamp_id")
    return int(args[0])
