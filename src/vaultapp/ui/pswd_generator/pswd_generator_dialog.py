from typing import Optional

from PySide6.QtWidgets import QDialog, QWidget, QVBoxLayout

from vaultapp.generated import Ui_PswdGeneratorDialog
from vaultapp.ui.pswd_generator import PswdGeneratorWidget


class PswdGeneratorDialog(QDialog):
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.ui = Ui_PswdGeneratorDialog()
        self.ui.setupUi(self)

        self._pswd_generator_widget = PswdGeneratorWidget(self, as_popup=True)

        self.layout = self.layout()
        self.layout.addWidget(self._pswd_generator_widget)

        self.password_generated = self._pswd_generator_widget.PASSWORD_GENERATED
        self.password_generated.connect(self.close)

