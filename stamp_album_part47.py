# === Stage 47: Подкоманды изменения ===
# Project: StampAlbum
def cmd_edit(args, stamps):
    if not args.stamp_id:
        print("Error: stamp_id is required for edit.")
        return 1

    target = None
    for stamp in stamps:
        if stamp["id"] == args.stamp_id:
            target = stamp
            break

    if target is None:
        print(f"Stamp {args.stamp_id} not found.")
        return 1

    if args.name is not None:
        target["name"] = args.name
    if args.country is not None:
        target["country"] = args.country
    if args.year is not None:
        target["year"] = args.year
    if args.value is not None:
        target["value"] = args.value

    print(f"Stamp {args.stamp_id} updated: {target['name']} ({target['country']}, {target['year']})")
    return 0


def cmd_delete(args, stamps):
    if not args.stamp_id:
        print("Error: stamp_id is required for delete.")
        return 1

    before = len(stamps)
    stamps = [s for s in stamps if s["id"] != args.stamp_id]
    removed = before - len(stamps)

    if removed == 0:
        print(f"Stamp {args.stamp_id} not found.")
        return 1

    print(f"Stamp {args.stamp_id} deleted.")
    return 0


def cmd_report(args, stamps, exchanges):
    if args.country:
        stamps = [s for s in stamps if s["country"] == args.country]
    if args.year:
        stamps = [s for s in stamps if s["year"] == args.year]
    if args.series:
        stamps = [s for s in stamps if s["series"] == args.series]

    print(f"Report: {args.country or 'all countries'}, "
          f"{args.year or 'all years'}, {args.series or 'all series'}")
    print(f"Total stamps: {len(stamps)}")
    print(f"Total exchanges: {len(exchanges)}")
    print()

    for stamp in stamps:
        print(f"{stamp['id']} | {stamp['name']} | {stamp['country']} | "
              f"{stamp['year']} | {stamp['value']}")


def build_subparsers(subparsers):
    p_edit = subparsers.add_parser("edit")
    p_edit.add_argument("--stamp_id", type=int)
    p_edit.add_argument("--name")
    p_edit.add_argument("--country")
    p_edit.add_argument("--year", type=int)
    p_edit.add_argument("--value", type=float)

    p_delete = subparsers.add_parser("delete")
    p_delete.add_argument("--stamp_id", type=int)

    p_report = subparsers.add_parser("report")
    p_report.add_argument("--country")
    p_report.add_argument("--year", type=int)
    p_report.add_argument("--series")
