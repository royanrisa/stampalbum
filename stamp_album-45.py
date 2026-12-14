# === Stage 45: Буфер журнала ===
# Project: StampAlbum
from collections import deque


class LogBuffer:
    """In-memory buffer that keeps only the last `capacity` messages."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self._messages = deque(maxlen=capacity)

    def add(self, message):
        self._messages.append(message)

    def __len__(self):
        return len(self._messages)

    def __iter__(self):
        return iter(self._messages)

    def __contains__(self, item):
        return item in self._messages
