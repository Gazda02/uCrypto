from __future__ import annotations

import math
from typing import Optional

from PySide6.QtCore import QObject, QElapsedTimer, Signal, Qt
from PySide6.QtGui import QMouseEvent

from vaultapp.crypto import MouseEntropyMixer
from vaultapp.models import EntropyResult


class MouseEntropyService(QObject):
    progress_changed = Signal(int)          # 0..100
    entropy_ready = Signal(EntropyResult)
    stopped = Signal()

    def __init__(self, min_distance_px: int = 5_000, parent: Optional[QObject] = None, mixer: Optional[MouseEntropyMixer] = None) -> None:
        super().__init__(parent)
        self._mixer = mixer if mixer is not None else MouseEntropyMixer()
        self._min_distance_px = min_distance_px

        self._timer = QElapsedTimer()
        self._running = False
        self._last_pos: Optional[tuple[float, float]] = None
        self._distance: float = 0.0

    def is_running(self) -> bool:
        return self._running

    def start(self) -> None:
        if self._running:
            return
        self._mixer.reset()
        self._distance = 0.0
        self._last_pos = None
        self._timer.start()
        self._running = True
        self.progress_changed.emit(0)

    def stop(self) -> None:
        if not self._running:
            return
        self._running = False
        self.stopped.emit()

    def on_mouse_move_event(self, event: QMouseEvent) -> None:
        """
        Adapter for Qt GUI layer. Extracts the minimal data and delegates to on_mouse_move().
        Do not store the event.
        """
        p = event.position()
        collecting = bool(event.buttons() & Qt.MouseButton.LeftButton)
        self.on_mouse_move(p.x(), p.y(), collecting=collecting)

    def on_mouse_move(self, x: float, y: float, *, collecting: bool) -> None:
        """
        collecting: np. czy LMB wciśnięty; widget decyduje kiedy realnie zbierać.
        """
        if not self._running:
            return

        if not collecting:
            return

        if self._last_pos is not None:
            dx = x - self._last_pos[0]
            dy = y - self._last_pos[1]
            self._distance += math.hypot(dx, dy)

        self._last_pos = (x, y)

        elapsed_ms = self._timer.elapsed()
        self._mixer.add_sample(x, y, elapsed_ms)

        progress = min(100, int(self._distance / self._min_distance_px * 100))
        self.progress_changed.emit(progress)

        if self._distance >= self._min_distance_px:
            data = self._mixer.last_output
            self.stop()
            self.entropy_ready.emit(EntropyResult(data))