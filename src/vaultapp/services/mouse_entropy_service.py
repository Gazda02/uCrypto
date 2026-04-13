from __future__ import annotations

from typing import Optional

from PySide6.QtCore import QObject, Signal

from vaultapp.crypto import MouseEntropyCollector
from vaultapp.models import EntropyResult


class MouseEntropyService:
    progress_changed = Signal(int)
    entropy_ready = Signal(EntropyResult)  # EntropyResult
    stopped = Signal()
    started = Signal()

    def __init__(self, target_bytes: int = 32, min_distance_px: int = 1000, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._collector = MouseEntropyCollector(target_bytes, min_distance_px, parent)
        self._current_widget: Optional[QObject] = None

        # forward sygnałów
        self._collector.progress_changed.connect(self.progress_changed)
        self._collector.entropy_ready.connect(self.entropy_ready)
        self._collector.stopped.connect(self._on_collector_stopped)

    def is_running(self) -> bool:
        return self._collector.is_running()

    def start(self, widget: QObject) -> None:
        """
        Starts entropy collection on a given widget.
        """
        if self.is_running():
            return

        self._current_widget = widget
        self._collector.start(widget)
        self.started.emit()

    def stop(self) -> None:
        """
        Stops entropy collection (safe to call multiple times).
        """
        self._collector.stop()

    def _on_collector_stopped(self) -> None:
        self._current_widget = None
        self.stopped.emit()