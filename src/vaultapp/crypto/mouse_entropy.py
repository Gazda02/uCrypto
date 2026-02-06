from __future__ import annotations

import hashlib
import math
import struct

from PySide6.QtCore import QElapsedTimer, QObject, QEvent, Signal, Qt

from vaultapp.models import EntropyResult


class MouseEntropyCollector(QObject):
    progress_changed = Signal(int)          # 0-100
    entropy_ready = Signal(EntropyResult)   # gotowe bajty
    stopped = Signal()

    def __init__(self, target_bytes: int = 32, min_distance_px: int = 1000, parent=None) -> None:
        super().__init__(parent)
        self._target_bytes = target_bytes
        self._min_distance_px = min_distance_px
        self._buffer = bytearray()
        self._last_hash = b"\x00" * 32
        self._counter = 0
        self._timer = QElapsedTimer()
        self._widget = None
        self._running = False
        self._last_pos = None
        self._distance = 0.0

    def is_running(self) -> bool:
        return self._running

    def start(self, widget) -> None:
        if self._running:
            return
        self._buffer.clear()
        self._last_hash = b"\x00" * 32
        self._counter = 0
        self._distance = 0.0
        self._last_pos = None
        self._widget = widget
        self._running = True
        self._timer.start()

        widget.setMouseTracking(True)
        widget.installEventFilter(self)

    def stop(self) -> None:
        if not self._running:
            return
        if self._widget:
            self._widget.removeEventFilter(self)
            self._widget.setMouseTracking(False)

        self._running = False
        self._widget = None
        self.stopped.emit()

    def eventFilter(self, obj, event) -> bool:
        if not self._running:
            return False

        if event.type() == QEvent.Type.MouseMove:
            if event.buttons() & Qt.MouseButton.LeftButton:
                self._mix(event.position().x(), event.position().y())
            return False

        return False

    def _mix(self, x: float, y: float) -> None:
        elapsed_ms = self._timer.elapsed()

        if self._last_pos is not None:
            dx = x - self._last_pos[0]
            dy = y - self._last_pos[1]
            self._distance += math.hypot(dx, dy)

        self._last_pos = (x, y)

        payload = struct.pack("<ffQI", x, y, elapsed_ms, self._counter) + self._last_hash
        h = hashlib.shake_256(payload).digest(self._target_bytes)

        self._last_hash = h
        self._buffer = h
        self._counter += 1

        progress = min(100, int(self._distance / self._min_distance_px * 100))
        self.progress_changed.emit(progress)

        if self._distance >= self._min_distance_px:
            self.stop()
            self.entropy_ready.emit(EntropyResult(self._buffer))