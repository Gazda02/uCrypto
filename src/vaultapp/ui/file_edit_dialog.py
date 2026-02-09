from __future__ import annotations

from PySide6.QtWidgets import QDialog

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
        self.pswd_change_widget = PswdChangeWidget(self)

        self.ui.stacked_widget.insertWidget(0, self.file_edit_widget)
        self.ui.stacked_widget.insertWidget(1, self.pswd_change_widget)

        self.ui.save_button.clicked.connect(self._on_save)
        self.ui.cancel_button.clicked.connect(self._on_cancel)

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
        old_password, new_password = self.pswd_change_widget.get_pswds()
        return old_password, new_password, entries