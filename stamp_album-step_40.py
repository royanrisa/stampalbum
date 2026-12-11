# === Stage 40: Карточка записи ===
# Project: StampAlbum
def render_stamp_card(stamp: dict, swap: list) -> str:
    """Render a compact card for a single stamp record with nested swaps."""
    lines = []
    lines.append(f"Stamp: {stamp['name']}")
    lines.append(f"Country: {stamp['country']}")
    lines.append(f"Year: {stamp['year']}")
    lines.append(f"Denomination: {stamp['denomination']}")
    if swap:
        lines.append("Swaps:")
        for item in swap:
            lines.append(f"  - {item['from_country']} -> {item['to_country']}")
    return "\n".join(lines)
