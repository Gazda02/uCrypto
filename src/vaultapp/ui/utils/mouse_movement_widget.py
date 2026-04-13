from typing import Optional

from PySide6.QtWidgets import QWidget

from vaultapp.generated import Ui_MouseMovementWidget


class MouseMovementWidget(QWidget):

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.ui = Ui_MouseMovementWidget()
        self.ui.setupUi(self)