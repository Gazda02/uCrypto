from __future__ import annotations

from typing import Optional

from PySide6.QtWidgets import QWidget, QLineEdit

from vaultapp.generated import Ui_PswdChangeWidget


class PswdChangeWidget(QWidget):
    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.ui = Ui_PswdChangeWidget()
        self.ui.setupUi(self)

        self.ui.show_old_pswd_check_box.checkStateChanged.connect(
            lambda: self._show_password(self.ui.old_master_pswd_edit, self.ui.show_old_pswd_check_box.isChecked())
        )
        self.ui.show_new_pswd_check_box.checkStateChanged.connect(
            lambda: self._show_password(self.ui.new_master_pswd_edit, self.ui.show_new_pswd_check_box.isChecked())
        )

    @staticmethod
    def _show_password(pswd_widget: QLineEdit, is_checked: bool) -> None:
        pswd_widget.setEchoMode(QLineEdit.EchoMode.Normal if is_checked else QLineEdit.EchoMode.Password)

    def get_pswds(self) -> tuple[str, str | None]:
        old_pswd = self.ui.old_master_pswd_edit.text().strip()
        new_pswd = self.ui.new_master_pswd_edit.text().strip()
        return old_pswd, new_pswd if new_pswd else None
