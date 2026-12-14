# === Stage 46: Подкоманды argparse ===
# Project: StampAlbum
import argparse
import sys


def build_parser():
    parser = argparse.ArgumentParser(
        prog="stampalbum",
        description="Stamp album: countries, years, series, exchange and catalogue numbers.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new stamp")
    add_parser.add_argument("name", help="Stamp name")
    add_parser.add_argument("country", help="Country of origin")
    add_parser.add_argument("year", type=int, help="Year of issue")
    add_parser.add_argument("value", type=float, help="Face value")

    list_parser = subparsers.add_parser("list", help="List all stamps")
    list_parser.add_argument("--country", help="Filter by country")
    list_parser.add_argument("--year", type=int, help="Filter by year")

    show_parser = subparsers.add_parser("show", help="Show stamp details")
    show_parser.add_argument("name", help="Stamp name")

    return parser


def do_add(args, stamps):
    stamps.append({"name": args.name, "country": args.country,
                   "year": args.year, "value": args.value})
    print(f"Added stamp '{args.name}' ({args.country}, {args.year}).")


def do_list(args, stamps):
    if args.country:
        stamps = [s for s in stamps if s["country"] == args.country]
    if args.year is not None:
        stamps = [s for s in stamps if s["year"] == args.year]
    if not stamps:
        print("No stamps found.")
        return
    for stamp in stamps:
        print(f"{stamp['name']} | {stamp['country']} | {stamp['year']} | {stamp['value']}")


def do_show(args, stamps):
    match = [s for s in stamps if s["name"] == args.name]
    if not match:
        print(f"No stamp named '{args.name}'.")
        return
    stamp = match[0]
    print(f"{stamp['name']} | {stamp['country']} | {stamp['year']} | {stamp['value']}")


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    stamps = []
    if args.command == "add":
        do_add(args, stamps)
    elif args.command == "list":
        do_list(args, stamps)
    elif args.command == "show":
        do_show(args, stamps)


if __name__ == "__main__":
    sys.exit(main())
