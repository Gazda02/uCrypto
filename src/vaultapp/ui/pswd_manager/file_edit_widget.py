from __future__ import annotations

from typing import List

from PySide6.QtCore import Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QWidget, QLineEdit, QVBoxLayout, QDialog

from vaultapp.generated import Ui_FileEditWidget
from vaultapp.models import DataVault
from vaultapp.models.entry import Entry
from vaultapp.ui.pswd_generator import PswdGeneratorDialog


class FileEditWidget(QWidget):
    def __init__(self, data_vault: DataVault | None = None, parent=None) -> None:
        super().__init__(parent)
        self.ui = Ui_FileEditWidget()
        self.ui.setupUi(self)

        self._model = QStandardItemModel(self)
        self.ui.entry_list.setModel(self._model)

        self._pswd_generator_dialog = PswdGeneratorDialog(self)

        self.ui.add_button.clicked.connect(self._on_add_button_clicked)
        self.ui.delete_button.clicked.connect(self._on_delete_button_clicked)
        self.ui.clear_button.clicked.connect(self._clear_fields)
        self.ui.show_pswd_check_box.checkStateChanged.connect(self._show_password)
        self.ui.entry_list.selectionModel().selectionChanged.connect(self._on_selection_changed)
        self.ui.generate_button.clicked.connect(self._on_generate_clicked)

        self._pswd_generator_dialog.password_generated.connect(self._set_password)

        if data_vault is not None:
            for entry in data_vault.entries:
                self._upsert_entry_in_model(entry)

    def _on_add_button_clicked(self) -> None:
        entry = Entry(
            title=self.ui.title_edit.text().strip(),
            url=self.ui.url_edit.text().strip(),
            username=self.ui.username_edit.text().strip(),
            password=self.ui.pswd_edit.text().strip(),
            notes=self.ui.textEdit.toPlainText().strip(),
            id=self._selected_entry().id if self._selected_entry() else None,
        )

        row = self._selected_row()
        self._upsert_entry_in_model(entry, row)

        self.ui.delete_button.setEnabled(False)
        self._clear_fields()

    def _on_delete_button_clicked(self) -> None:
        row = self._selected_row()
        if row is None:
            return

        self._model.removeRow(row)

        self._clear_fields()
        self.ui.delete_button.setEnabled(False)

    def get_entry_list(self) -> List[Entry]:
        entries = []
        for row in range(self._model.rowCount()):
            item = self._model.item(row)
            entry = item.data(Qt.ItemDataRole.UserRole)
            if entry is not None:
                entries.append(entry)

        return entries

    def _on_selection_changed(self) -> None:
        entry = self._selected_entry()
        if not entry:
            self.ui.delete_button.setEnabled(False)
            return

        self.ui.delete_button.setEnabled(True)
        self._fill_fields(entry)

    def _on_generate_clicked(self):
        self._pswd_generator_dialog.exec()

    def _set_password(self, password: str) -> None:
        self.ui.pswd_edit.setText(password)

    def _upsert_entry_in_model(self, entry: Entry, row: int | None = None) -> None:
        item = QStandardItem(entry.title)
        item.setData(entry, Qt.ItemDataRole.UserRole)
        item.setEditable(False)

        if row is None:
            self._model.appendRow(item)
            return

        self._model.insertRow(row, item)
        self._model.removeRow(row + 1)

    def _selected_row(self) -> int | None:
        indexes = self.ui.entry_list.selectionModel().selectedIndexes()
        return indexes[0].row() if indexes else None

    def _selected_entry(self) -> Entry | None:
        row = self._selected_row()
        if row is None:
            return None

        item = self._model.item(row)
        return item.data(Qt.ItemDataRole.UserRole)

    def _fill_fields(self, entry: Entry) -> None:
        self.ui.title_edit.setText(entry.title)
        self.ui.url_edit.setText(entry.url)
        self.ui.username_edit.setText(entry.username)
        self.ui.pswd_edit.setText(entry.password)
        self.ui.textEdit.setPlainText(entry.notes)

    def _clear_fields(self) -> None:
        self.ui.title_edit.clear()
        self.ui.url_edit.clear()
        self.ui.username_edit.clear()
        self.ui.pswd_edit.clear()
        self.ui.textEdit.clear()
        self.ui.entry_list.clearSelection()

    def _show_password(self) -> None:
        self.ui.pswd_edit.setEchoMode(
            QLineEdit.EchoMode.Normal if self.ui.show_pswd_check_box.isChecked() else QLineEdit.EchoMode.Password
        )
