# === Stage 52: Постраничная навигация ===
# Project: StampAlbum
from __future__ import annotations


class PageWindow:
    """A device-agnostic paged view over a list of items.

    The window never touches a real terminal; it only exposes the
    current index and a helper that returns the index of the item
    shown on the previous or next page.  The caller decides how the
    window is rendered.
    """

    def __init__(self, items, per_page=10):
        self._items = list(items)
        self._per_page = max(1, per_page)
        self._page = 0
        self._index = 0
        self._advance()

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        for item in self._items:
            yield item

    def __getitem__(self, key):
        if isinstance(key, slice):
            return [self._items[i] for i in range(*key.indices(len(self._items)))]
        return self._items[key]

    @property
    def items(self):
        return self._items

    @property
    def per_page(self):
        return self._per_page

    @property
    def page(self):
        return self._page

    @property
    def total_pages(self):
        return (len(self._items) + self._per_page - 1) // self._per_page

    @property
    def current(self):
        return self._items[self._index]

    @property
    def current_index(self):
        return self._index

    def _page_bounds(self):
        start = self._page * self._per_page
        end = start + self._per_page
        return start, end

    def _advance(self):
        start, end = self._page_bounds()
        self._index = start if start < len(self._items) else len(self._items) - 1

    def go_next(self):
        if self._page < self.total_pages - 1:
            self._page += 1
            self._advance()
            return True
        return False

    def go_previous(self):
        if self._page > 0:
            self._page -= 1
            self._advance()
            return True
        return False

    def next_index(self):
        """Return the index of the first item on the page after the
        current one, or -1 when the current page is already the last."""
        if self._page >= self.total_pages - 1:
            return -1
        start, _ = self._page_bounds()
        return start

    def previous_index(self):
        """Return the index of the first item on the page before the
        current one, or -1 when the current page is already the first."""
        if self._page <= 0:
            return -1
        start, _ = self._page_bounds()
        return start - self._per_page
