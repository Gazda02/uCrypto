from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Signal, QUrl
from PySide6.QtGui import QGuiApplication, QDesktopServices
from PySide6.QtWidgets import QWidget

from vaultapp.generated import Ui_PswdDetailsWidget
from vaultapp.models import DataVault, Entry
from vaultapp.ui.file_edit_dialog import FileEditDialog


class PswdDetailsWidget(QWidget):
    close_vault_request = Signal(DataVault)
    edit_vault_request = Signal(DataVault)

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.ui = Ui_PswdDetailsWidget()
        self.ui.setupUi(self)

        self._vault: Optional[DataVault] = None
        self._current_entry: Optional[Entry] = None

        self.ui.close_vault_button.clicked.connect(self._close_vault)
        self.ui.edit_entry_button.clicked.connect(self._edit_vault)
        self.ui.go_to_url_button.clicked.connect(self._open_url)
        self.ui.pswd_copy_button.clicked.connect(
            lambda: self._copy_to_clipboard(self.ui.pswd_value_edit.text())
        )
        self.ui.username_copy_utton.clicked.connect(
            lambda: self._copy_to_clipboard(self.ui.username_value_label.text())
        )
        self.ui.url_copy_button.clicked.connect(
            lambda: self._copy_to_clipboard(self.ui.url_value_label.text())
        )

    def set_vault(self, vault: DataVault) -> None:
        self._vault = vault
        self.ui.vault_uuid_label.setText(vault.vault_uuid)
        self.ui.revision_value_label.setText(str(vault.revision))
        self.ui.updated_at_value_label.setText(vault.updated_at)

    def set_entry(self, entry_title: str) -> None:
        if self._vault is None:
            self._clear_entry()
            return

        entry = next((e for e in self._vault.entries if e.title == entry_title), None)
        if entry is None:
            self._clear_entry()
            return

        self._current_entry = entry
        self.ui.entry_id_value_label.setText(entry.id)
        self.ui.title_value_label.setText(entry.title)
        self.ui.username_value_label.setText(entry.username)
        self.ui.pswd_value_edit.setText(entry.password)
        self.ui.url_value_label.setText(entry.url)
        self.ui.notes_value_label.setText(entry.notes)

    def _clear_entry(self) -> None:
        self._current_entry = None
        self.ui.entry_id_value_label.setText("")
        self.ui.title_value_label.setText("")
        self.ui.username_value_label.setText("")
        self.ui.pswd_value_edit.setText("")
        self.ui.url_value_label.setText("")
        self.ui.notes_value_label.setText("")

    def _close_vault(self) -> None:
        self._clear_entry()
        self.close_vault_request.emit(self._vault)
        self._vault = None
        self._entry = None

    def _edit_vault(self) -> None:
        self.edit_vault_request.emit(self._vault)

    def _open_url(self) -> None:
        QDesktopServices.openUrl(QUrl(self.ui.url_value_label.text()))

    @staticmethod
    def _copy_to_clipboard(text: str) -> None:
        QGuiApplication.clipboard().setText(text)