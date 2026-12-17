# === Stage 50: Отмена и повтор ===
# Project: StampAlbum
class StampOperationError(Exception):
    """Raised when an operation cannot be undone or redone."""


class StampAlbumHistory:
    """Undo/redo stack for stamp-album operations.

    Supports undo of the last action and redo from the stack.
    """

    def __init__(self, max_size=None):
        self._undo_stack = []
        self._redo_stack = []
        self.max_size = max_size

    def push(self, operation):
        """Record an operation so it can be undone later."""
        self._undo_stack.append(operation)
        if self.max_size is not None:
            while len(self._undo_stack) > self.max_size:
                self._undo_stack.pop(0)
        self._redo_stack.clear()

    def undo(self):
        """Undo the most recent operation.

        Returns the undone operation or raises StampOperationError
        when nothing is available.
        """
        if not self._undo_stack:
            raise StampOperationError("No operation to undo")
        operation = self._undo_stack.pop()
        self._redo_stack.append(operation)
        return operation

    def redo(self):
        """Redo the last undone operation.

        Returns the redone operation or raises StampOperationError
        when nothing is available.
        """
        if not self._redo_stack:
            raise StampOperationError("No operation to redo")
        operation = self._redo_stack.pop()
        self._undo_stack.append(operation)
        return operation

    def has_undo(self):
        """Return True when an undo is available."""
        return bool(self._undo_stack)

    def has_redo(self):
        """Return True when a redo is available."""
        return bool(self._redo_stack)

    def clear(self):
        """Reset both stacks, keeping the configured maximum size."""
        self._undo_stack.clear()
        self._redo_stack.clear()
