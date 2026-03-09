from __future__ import annotations

from importlib.metadata import entry_points
from pathlib import Path
from typing import Optional

from PySide6.QtCore import QItemSelectionModel, QModelIndex, Signal, Qt, QUrl, QByteArray
from PySide6.QtGui import QStandardItemModel, QStandardItem, QDesktopServices, QGuiApplication, QIcon, QPixmap
from PySide6.QtWidgets import QWidget, QAbstractItemView, QFileDialog, QLineEdit

from vaultapp.generated import Ui_PswdManagerWidget
from vaultapp.models import DataVault, Entry
from vaultapp.services import VaultService
from vaultapp.storage import VaultStoreJson
from .file_edit_dialog import FileEditDialog
from .file_new_dialog import FileNewDialog


class PswdManagerWidget(QWidget):
    update_status_request = Signal(str)

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.ui = Ui_PswdManagerWidget()
        self.ui.setupUi(self)

        self._name = 'Password Manager'
        self._filename_to_open: str | None = None
        self._open_vaults: dict[str, DataVault] = {}
        self._vault_service = VaultService(VaultStoreJson(None))

        self.ui.stacked_widget.setCurrentWidget(self.ui.master_pswd_page)
        self.ui.login_button.setEnabled(False)

        self._model = QStandardItemModel(self)
        self.ui.file_tree_view.setModel(self._model)
        self.ui.file_tree_view.setHeaderHidden(True)
        self.ui.file_tree_view.setRootIsDecorated(False)
        self.ui.file_tree_view.setIndentation(14)
        self.ui.file_tree_view.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self._set_connections()
        self._set_tree_view_icons()

    def _set_connections(self) -> None:
        self.ui.login_button.clicked.connect(self._on_login)
        self.ui.show_pswd_check_box.checkStateChanged.connect(self._on_show_password)
        self.ui.select_folder_button.clicked.connect(self._on_select_folder)
        self.ui.add_file_button.clicked.connect(self._open_new_file_dialog)
        self.ui.file_tree_view.selectionModel().currentChanged.connect(self._on_file_selection_changed)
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

    def _set_tree_view_icons(self) -> None:
        pix_lock = QPixmap(":/icons/lock.png")
        pix_unlock = QPixmap(":/icons/unlock.png")
        pix_entry = QPixmap(":/icons/entry.png")

        self.lock_icon = QIcon()
        self.unlock_icon = QIcon()
        self.entry_icon = QIcon()

        for mode in (QIcon.Mode.Normal, QIcon.Mode.Active, QIcon.Mode.Selected):
            self.lock_icon.addPixmap(pix_lock, mode, QIcon.State.Off)
            self.unlock_icon.addPixmap(pix_unlock, mode, QIcon.State.Off)
            self.entry_icon.addPixmap(pix_entry, mode, QIcon.State.Off)

    def _on_select_folder(self) -> None:
        if folder := QFileDialog.getExistingDirectory(self,"Select vault folder"):
            self._load_path(Path(folder))

    def _load_path(self, path: Path) -> None:
        self.ui.add_file_button.setEnabled(True)
        self._load_json_files(path)

        self._vault_service.set_path(path)

    def _load_json_files(self, folder: Path) -> None:
        self._open_vaults = {}
        self.ui.stacked_widget.setCurrentWidget(self.ui.master_pswd_page)
        self._model.removeRows(0, self._model.rowCount())

        count = 0
        for path in sorted(folder.glob("*.json")):
            item = QStandardItem(path.name)
            item.setEditable(False)
            item.setIcon(self.lock_icon)
            self._model.appendRow(item)
            count += 1

        if count:
            self._update_status(f"Successfully loaded {count} file(s)")
        else:
            self._update_status(f"No files found")

    def _open_new_file_dialog(self) -> None:
        if self._vault_service.get_path() is None:
            self._update_status("Select a folder first")
            return

        dialog = FileNewDialog(self._vault_service, None)
        dialog.exec()
        # TODO: obsługa błędów, popup windows
        self._load_json_files(self._vault_service.get_path())

    def _on_file_selection_changed(self, current: QModelIndex, _: QModelIndex) -> None:
        if not current.isValid():
            return

        if not current.parent().isValid():
            self._on_file_selected(current)
            return

        self._on_entry_selected(current)

    def _on_file_selected(self, current: QModelIndex) -> None:
        filename = current.data()

        if filename in self._open_vaults:
            self._on_entry_selected(self._model.index(0, 0, current))
            return

        self._filename_to_open = filename
        self.ui.stacked_widget.setCurrentWidget(self.ui.master_pswd_page)
        self.ui.login_button.setEnabled(True)

    def _on_login(self) -> None:
        if self._filename_to_open is None:
            self._update_status("Select a file first")

        try:
            vault = self._vault_service.load_vault(self._filename_to_open, password=self.ui.password_edit.text().strip())
            self._open_vaults[self._filename_to_open] = vault
            self._set_entries_in_treeview()
        except Exception as exc:
            self._update_status(f"File can't be loaded: {exc}")
            return

        self._update_status(f"Successfully logged in to {self._filename_to_open} vault")
        self._filename_to_open = None
        self.ui.password_edit.setText("")

    def _set_entries_in_treeview(self) -> None:
        for row in range(self._model.rowCount()):
            item = self._model.item(row)
            if item.text() == self._filename_to_open:
                item.setIcon(self.unlock_icon)
                item.removeRows(0, item.rowCount())
                for entry in self._open_vaults[self._filename_to_open].entries:
                    child = QStandardItem(entry.title)
                    child.setData(entry.id, Qt.ItemDataRole.UserRole)
                    child.setEditable(False)
                    child.setIcon(self.entry_icon)
                    item.appendRow(child)

                if item.rowCount() > 0:
                    parent_index = item.index()
                    self.ui.file_tree_view.expand(parent_index)

                    first_child_index = item.child(0).index()
                    self.ui.file_tree_view.selectionModel().setCurrentIndex(
                        first_child_index,
                        QItemSelectionModel.SelectionFlag.ClearAndSelect,
                    )
                break

    def _on_entry_selected(self, current: QModelIndex) -> None:
        entry_id = current.data(Qt.ItemDataRole.UserRole)
        parent_index = current.parent()
        filename = parent_index.data() if parent_index.isValid() else None

        if filename is not None:
            vault = self._open_vaults.get(filename)
            if vault is not None:
                self.ui.vault_uuid_label.setText(vault.vault_uuid)
                self.ui.revision_value_label.setText(str(vault.revision))
                self.ui.updated_at_value_label.setText(vault.updated_at)
                self._set_entry_to_display(next((e for e in vault.entries if e.id == entry_id), None))
                self.ui.stacked_widget.setCurrentWidget(self.ui.pswd_details_page)
                return

    def _set_entry_to_display(self, entry: Entry | None) -> None:
        if entry is None:
            self._clear_entry()
            self._update_status("Unable to load entry")
            return

        self._current_entry = entry
        self.ui.entry_id_value_label.setText(entry.id)
        self.ui.title_value_label.setText(entry.title)
        self.ui.username_value_label.setText(entry.username)
        self.ui.pswd_value_edit.setText(entry.password)
        self.ui.url_value_label.setText(entry.url)
        self.ui.notes_value_label.setText(entry.notes)
        self._update_status(f'Successfully loaded entry {entry.title}')

    def _clear_entry(self) -> None:
        self.ui.entry_id_value_label.setText("")
        self.ui.title_value_label.setText("")
        self.ui.username_value_label.setText("")
        self.ui.pswd_value_edit.setText("")
        self.ui.url_value_label.setText("")
        self.ui.notes_value_label.setText("")

    def _close_vault(self) -> None:
        vault_id = self.ui.vault_uuid_label.text()
        filename_to_close = next((k for k, v in self._open_vaults.items() if v.vault_uuid == vault_id), None)

        if filename_to_close is None:
            self._update_status("Unable to close vault. Vault uuid not found.")
            return

        if self._open_vaults.pop(filename_to_close, None) is None:
            self._update_status("Unable to close vault. Vault is closed.")
            return

        for row in range(self._model.rowCount()):
            item = self._model.item(row)
            if item.text() == filename_to_close:
                item.setIcon(self.lock_icon)
                item.removeRows(0, item.rowCount())
                break

        self.ui.stacked_widget.setCurrentWidget(self.ui.master_pswd_page)
        self._update_status(f'Vault "{filename_to_close}" has been closed')

    def _edit_vault(self) -> None:
        vault_id = self.ui.vault_uuid_label.text()
        filename_to_change, vault_to_change = next(
            ((k, v) for k, v in self._open_vaults.items() if v.vault_uuid == vault_id),
            None
        )

        file_edit_dialog = FileEditDialog(vault_to_change)
        if file_edit_dialog.exec() == file_edit_dialog.SAVE:
            old_pswd, new_pswd, entries = file_edit_dialog.get_data()

            new_vault = DataVault(
                vault_uuid=vault_to_change.vault_uuid,
                revision=vault_to_change.revision,
                entries=entries,
            )

            try:
                self._open_vaults[filename_to_change] = self._vault_service.update_vault(
                                                            filename_to_change,
                                                            vault=new_vault,
                                                            old_password=old_pswd,
                                                            new_password=new_pswd
                                                        )
                self._update_status(f'Vault "{filename_to_change}" was updated')
            except Exception as exc:
                self._update_status(f"Failed to edit vault: {exc}")

    def _update_status(self, message: str) -> None:
        self.update_status_request.emit(message)

    def _on_show_password(self) -> None:
        self.ui.password_edit.setEchoMode(
            QLineEdit.EchoMode.Normal if self.ui.show_pswd_check_box.isChecked() else QLineEdit.EchoMode.Password
        )

    def _open_url(self) -> None:
        QDesktopServices.openUrl(QUrl(self.ui.url_value_label.text()))

    @staticmethod
    def _copy_to_clipboard(text: str) -> None:
        QGuiApplication.clipboard().setText(text)

    def closeEvent(self, event) -> None:
        self._open_vaults.clear()
        super().closeEvent(event)

    def get_name(self) -> str:
        return self._name

    def get_path(self) -> Path:
        return self._vault_service.get_path()

    def get_spliter_ratio(self) -> QByteArray:
        return self.ui.splitter.saveState()

    def set_path(self, path: Path) -> None:
        if path:
            self._load_path(path)

    def set_spliter_ratio(self, ratio: QByteArray) -> None:
        if ratio:
            self.ui.splitter.restoreState(ratio)