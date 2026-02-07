from __future__ import annotations

from dataclasses import dataclass
from typing import List
from uuid import uuid4

from PySide6.QtCore import Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QWidget, QLineEdit

from vaultapp.generated import Ui_FileEditWidget
from vaultapp.models.entry import Entry


class FileEditWidget(QWidget):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.ui = Ui_FileEditWidget()
        self.ui.setupUi(self)

        self._entries: list[Entry] = []
        self._model = QStandardItemModel(self)
        self.ui.entry_list.setModel(self._model)

        self.ui.add_entry_button.clicked.connect(self._on_add_entry)
        self.ui.delete_entry_button.clicked.connect(self._on_delete_entry)
        self.ui.show_pswd_check_box.checkStateChanged.connect(self._show_password)
        self.ui.entry_list.selectionModel().selectionChanged.connect(
            self._on_selection_changed
        )

    def _on_add_entry(self) -> None:
        title = self.ui.title_edit.text().strip()
        url = self.ui.url_edit.text().strip()
        username = self.ui.username_edit.text().strip()
        password = self.ui.pswd_edit.text().strip()
        notes = self.ui.textEdit.toPlainText().strip()

        entry = Entry(
            title=title,
            url=url,
            username=username,
            password=password,
            notes=notes,
        )

        for entry in self._entries:
            if entry.title == title:
                self._entries.remove(entry)

        self._entries.append(entry)

        item = QStandardItem(entry.title)
        item.setData(entry.id, Qt.ItemDataRole.UserRole)
        item.setEditable(False)
        self._model.appendRow(item)

        self.ui.delete_entry_button.setEnabled(False)
        self._clear_fields()

    def _on_selection_changed(self) -> None:
        indexes = self.ui.entry_list.selectionModel().selectedIndexes()
        if not indexes:
            self.ui.delete_entry_button.setEnabled(False)
            return

        self.ui.delete_entry_button.setEnabled(True)
        entry_id = indexes[0].data(Qt.ItemDataRole.UserRole)
        entry = self._find_entry(entry_id)
        if entry:
            self._fill_fields(entry)

    def _on_delete_entry(self) -> None:
        indexes = self.ui.entry_list.selectionModel().selectedIndexes()
        if not indexes:
            return

        index = indexes[0]
        entry_id = index.data(Qt.ItemDataRole.UserRole)

        self._entries = [e for e in self._entries if e.id != entry_id]
        self._model.removeRow(index.row())

        self._clear_fields()
        self.ui.delete_entry_button.setEnabled(False)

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

    def _show_password(self) -> None:
        self.ui.pswd_edit.setEchoMode(
            QLineEdit.EchoMode.Normal if self.ui.show_pswd_check_box.isChecked() else QLineEdit.EchoMode.Password
        )

    def _find_entry(self, entry_id: str) -> Entry | None:
        for entry in self._entries:
            if entry.id == entry_id:
                return entry
        return None

    def get_entry_list(self) -> List[Entry]:
        return list(self._entries)