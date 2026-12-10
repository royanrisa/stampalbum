# === Stage 39: Отчёт в Markdown ===
# Project: StampAlbum
"""StampAlbum: Markdown report export for stamp collection reports."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class MarkdownTable:
    """A simple Markdown table built from a header and rows."""

    header: tuple[str, ...]
    rows: list[tuple[str, ...]]

    def _render_row(self, cells: Iterable[str]) -> str:
        rendered = [str(cell) for cell in cells]
        return "| " + " | ".join(rendered) + " |"

    def _render_separator(self) -> str:
        widths = [len(header) for header in self.header]
        for row in self.rows:
            for index, cell in enumerate(row):
                widths[index] = max(widths[index], len(cell))
        separator_cells = ["---"] * len(self.header)
        return self._render_row(separator_cells)

    def render(self) -> str:
        lines: list[str] = []
        lines.append(self._render_row(self.header))
        lines.append(self._render_separator())
        for row in self.rows:
            lines.append(self._render_row(row))
        return "\n".join(lines)


def export_report_table(title: str, header: tuple[str, ...], rows: Iterable[Iterable[str]]) -> str:
    """Render a Markdown table with a title line for a StampAlbum report."""
    rendered_rows = [tuple(str(cell) for cell in row) for row in rows]
    table = MarkdownTable(header=header, rows=rendered_rows)
    return f"#{title}\n\n{table.render()}"
