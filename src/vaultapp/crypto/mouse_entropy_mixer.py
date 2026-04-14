from __future__ import annotations

import hashlib
import struct


class MouseEntropyMixer:
    def __init__(self, target_bytes: int = 32) -> None:
        self._target_bytes = target_bytes
        self._last_hash: bytes = b"\x00" * 32
        self._counter: int = 0
        self._last_output: bytes = b""

    def reset(self) -> None:
        self._last_hash = b"\x00" * 32
        self._counter = 0
        self._last_output = b""

    def add_sample(self, x: float, y: float, elapsed_ms: int) -> bytes:
        payload = struct.pack("<ffQI", x, y, elapsed_ms, self._counter) + self._last_hash
        out = hashlib.shake_256(payload).digest(self._target_bytes)

        self._last_hash = out
        self._last_output = out
        self._counter += 1
        return out

    @property
    def last_output(self) -> bytes:
        return self._last_output