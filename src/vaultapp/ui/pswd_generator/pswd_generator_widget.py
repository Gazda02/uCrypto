from typing import Optional

from PySide6.QtWidgets import QWidget

from vaultapp.generated import Ui_PswdGeneratortWidget
from vaultapp.generated import Ui_MouseMovementWidget
from vaultapp.ui.utils.mouse_movement_widget import MouseMovementWidget


class PswdGeneratorWidget(QWidget):
    NAME = 'Password Generator'

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.ui = Ui_PswdGeneratortWidget()
        self.ui.setupUi(self)
        
        self.mouse_movement_widget = MouseMovementWidget()

        self.ui.stackedWidget.setCurrentIndex(0)
        self.ui.stackedWidget.insertWidget(1, self.mouse_movement_widget)


