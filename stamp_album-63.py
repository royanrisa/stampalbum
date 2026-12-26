# === Stage 63: События приложения ===
# Project: StampAlbum
"""StampAlbum module: application events for the 'stamp' entity.

This module implements the event subsystem: subscribing to 'stamp'
changes and invoking the registered handlers. It is self-contained and
depends only on the Python standard library.
"""

from collections.abc import Callable, Hashable


class StampEvent:
    """Represents a change event of a stamp entity.

    Attributes:
        stamp_id: the identifier of the changed stamp.
        action: the action that triggered the event.
        stamp: the stamp payload (a Stamp dataclass).
    """

    def __init__(self, stamp_id: Hashable, action: str, stamp: object) -> None:
        self.stamp_id = stamp_id
        self.action = action
        self.stamp = stamp


class StampEventEmitter:
    """Emits and dispatches events for the 'stamp' entity.

    Handlers are registered through :meth:`subscribe`. When an event is
    emitted, every registered handler is invoked with the event object.
    """

    def __init__(self) -> None:
        self._handlers: list[Callable[[StampEvent], object]] = []

    def subscribe(self, handler: Callable[[StampEvent], object]) -> None:
        """Register a handler to be called on every stamp event.

        The same handler may be subscribed multiple times; each
        registration is stored separately and will be invoked each time
        an event is emitted.
        """
        self._handlers.append(handler)

    def unsubscribe(self, handler: Callable[[StampEvent], object]) -> None:
        """Remove a previously registered handler.

        Removing a handler that was never registered is a no-op.
        """
        try:
            self._handlers.remove(handler)
        except ValueError:
            pass

    def emit(self, event: StampEvent) -> None:
        """Dispatch an event to all registered handlers.

        Handlers are invoked in the order they were registered. If a
        handler raises, the remaining handlers are still invoked; the
        exception is re-raised after the loop completes.
        """
        for handler in self._handlers:
            handler(event)
