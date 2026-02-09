from __future__ import annotations

from PySide6.QtWidgets import QDialog, QLineEdit

from vaultapp.generated import Ui_FileEditDialog
from vaultapp.models import DataVault, Entry
from vaultapp.ui.file_edit_widget import FileEditWidget
from vaultapp.ui.pswd_change_widget import PswdChangeWidget


class FileEditDialog(QDialog):
    SAVE = QDialog.DialogCode.Accepted
    CANCEL = QDialog.DialogCode.Rejected

    def __init__(self, data_vault: DataVault, parent=None) -> None:
        super().__init__(parent)
        self.ui = Ui_FileEditDialog()
        self.ui.setupUi(self)

        self.file_edit_widget = FileEditWidget(data_vault, self)

        self.ui.stacked_widget.insertWidget(0, self.file_edit_widget)
        self.ui.stacked_widget.setCurrentIndex(0)

        self.ui.save_button.clicked.connect(self._on_save)
        self.ui.cancel_button.clicked.connect(self._on_cancel)
        self.ui.show_old_pswd_check_box.checkStateChanged.connect(
            lambda: self._show_password(self.ui.old_master_pswd_edit, self.ui.show_old_pswd_check_box.isChecked())
        )
        self.ui.show_new_pswd_check_box.checkStateChanged.connect(
            lambda: self._show_password(self.ui.new_master_pswd_edit, self.ui.show_new_pswd_check_box.isChecked())
        )

    def _on_save(self) -> None:
        current = self.ui.stacked_widget.currentIndex()

        if current == 0:
            self.ui.stacked_widget.setCurrentIndex(1)
        else:
            self.accept()

    def _on_cancel(self) -> None:
        self.reject()

    def get_data(self) -> tuple[str, str | None, list[Entry]]:
        entries = self.file_edit_widget.get_entry_list()
        old_pswd = self.ui.old_master_pswd_edit.text().strip()
        new_pswd = self.ui.new_master_pswd_edit.text().strip()
        return old_pswd, new_pswd, entries

    @staticmethod
    def _show_password(pswd_widget: QLineEdit, is_checked: bool) -> None:
        pswd_widget.setEchoMode(QLineEdit.EchoMode.Normal if is_checked else QLineEdit.EchoMode.Password)