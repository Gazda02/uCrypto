from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QLineEdit

from vaultapp.generated import Ui_MasterPswdWidget


class MasterPswdWidget(QWidget):
    login_requested = Signal(str, str)

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._filename: Optional[str] = None

        self.ui = Ui_MasterPswdWidget()
        self.ui.setupUi(self)

        self.ui.login_button.setEnabled(False)
        self.ui.login_button.clicked.connect(self._on_login_clicked)
        self.ui.show_pswd_check_box.checkStateChanged.connect(self._show_password)

    def set_filename(self, filename: str | None) -> None:
        self._filename = filename if filename else None
        self.ui.login_button.setEnabled(bool(self._filename))

    def _on_login_clicked(self) -> None:
        if not self._filename:
            return

        password = self.ui.password_edit.text()
        self.ui.password_edit.setText('')
        self.login_requested.emit(self._filename, password)

    def _show_password(self) -> None:
        self.ui.password_edit.setEchoMode(
            QLineEdit.EchoMode.Normal if self.ui.show_pswd_check_box.isChecked() else QLineEdit.EchoMode.Password
        )