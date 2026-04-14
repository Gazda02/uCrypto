from typing import Optional

from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QMouseEvent, QShowEvent, QHideEvent, QCloseEvent
from PySide6.QtWidgets import QWidget

from vaultapp.generated import Ui_MouseMovementWidget
from vaultapp.services import MouseEntropyService


class MouseMovementWidget(QWidget):
    entropy_ready = Signal(object)

    def __init__(self, parent: Optional[QWidget] = None, entropy_service: Optional[MouseEntropyService] = None) -> None:
        super().__init__(parent)
        self.ui = Ui_MouseMovementWidget()
        self.ui.setupUi(self)

        self._service = entropy_service if entropy_service is not None else MouseEntropyService()

        # UI init
        self.ui.data_progress_bar.setRange(0, 100)
        self.ui.data_progress_bar.setValue(0)

        # chcemy dostawać mouseMoveEvent nawet bez przycisku (do liczenia dystansu),
        # ale "collecting" będzie tylko gdy LMB wciśnięty
        self.setMouseTracking(True)

        # połączenia sygnałów serwisu -> UI
        self._service.progress_changed.connect(self._on_progress_changed)
        self._service.entropy_ready.connect(self._on_entropy_ready)

    def start_collection(self) -> None:
        """Call this when the flow/dialog is shown, and you want to start collecting."""
        self.ui.data_progress_bar.setValue(0)
        self._service.start()

    def stop_collection(self) -> None:
        self._service.stop()

    def showEvent(self, event: QShowEvent) -> None:
        super().showEvent(event)
        self.start_collection()

    def hideEvent(self, event: QHideEvent) -> None:
        self._service.stop()
        super().hideEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        self._service.on_mouse_move_event(event)
        super().mouseMoveEvent(event)

    def closeEvent(self, event: QCloseEvent) -> None:
        self._service.stop()
        super().closeEvent(event)

    def _on_progress_changed(self, value: int) -> None:
        self.ui.data_progress_bar.setValue(value)

    def _on_entropy_ready(self, result) -> None:
        # forward na zewnątrz jeśli chcesz spinać to bezpośrednio z innymi komponentami UI
        self.entropy_ready.emit(result)

        # UI: 100% i komunikat
        self.ui.data_progress_bar.setValue(100)
