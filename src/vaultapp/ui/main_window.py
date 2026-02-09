from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QModelIndex, QItemSelectionModel, QSettings, QPoint, QSize
from PySide6.QtWidgets import QFileDialog, QMainWindow, QAbstractItemView, QWidget, QDialog
from PySide6.QtGui import QStandardItem, QStandardItemModel

from vaultapp.generated import Ui_MainWindow
from vaultapp.models import DataVault
from vaultapp.services import VaultService
from vaultapp.storage import VaultStoreJson
from vaultapp.ui.file_edit_dialog import FileEditDialog
from vaultapp.ui.file_new_dialog import FileNewDialog
from vaultapp.ui.master_pswd_widget import MasterPswdWidget
from vaultapp.ui.pswd_details_widget import PswdDetailsWidget


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self._open_vaults: dict[str, DataVault] = {}

        self.pswd_details_widget = PswdDetailsWidget()
        self.master_pswd_widget = MasterPswdWidget()
        self.vault_service: VaultService | None = None

        self._set_spliter_widget(self.master_pswd_widget)

        self.model = QStandardItemModel(self)
        self.model.setHorizontalHeaderLabels(["Vault files"])
        self.ui.file_tree_view.setModel(self.model)
        self.ui.file_tree_view.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.ui.select_folder_button.clicked.connect(self._select_folder)
        self.ui.add_file_button.clicked.connect(self._open_new_file_dialog)
        self.ui.file_tree_view.selectionModel().currentChanged.connect(
            self._on_file_selection_changed
        )

        self.master_pswd_widget.login_requested.connect(self._on_login_requested)
        self.pswd_details_widget.close_vault_request.connect(self._close_vault)
        self.pswd_details_widget.edit_vault_request.connect(self._edit_vault)

        self._settings = QSettings("VaultApp", "VaultApp")
        self._restore_window_settings()

    def closeEvent(self, event) -> None:
        self._save_window_settings()
        self._open_vaults.clear()
        super().closeEvent(event)

    def _select_folder(self) -> None:
        folder = QFileDialog.getExistingDirectory(
            self,
            "Select vault folder",
        )

        if folder:
            self._load_path(Path(folder))

    def _load_path(self, path: Path) -> None:
        self.ui.add_file_button.setEnabled(True)
        self._load_json_files(path)

        if self.vault_service is None:
            self.vault_service = VaultService(VaultStoreJson(path))
        else:
            self.vault_service.set_path(path)

    def _load_json_files(self, folder: Path) -> None:
        self.model.removeRows(0, self.model.rowCount())

        count = 0
        for path in sorted(folder.glob("*.json")):
            item = QStandardItem(path.name)
            item.setEditable(False)
            self.model.appendRow(item)
            count += 1

        if count:
            self._update_statusbar(f"Successfully loaded {count} file(s)")
        else:
            self._update_statusbar(f"No files found")

    def _open_new_file_dialog(self) -> None:
        if self.vault_service is None:
            self._update_statusbar("Select a folder first")
            return

        dialog = FileNewDialog(self.vault_service, None)
        dialog.exec()
        self._load_json_files(self.vault_service.get_path())

    def _on_login_requested(self, filename: str, password: str) -> None:
        try:
            vault = self.vault_service.load_vault(filename, password=password)
            self._open_vaults[filename] = vault
        except Exception as exc:
            self._update_statusbar(f"File can't be loaded: {exc}")
            return

        for row in range(self.model.rowCount()):
            item = self.model.item(row)
            if item.text() == filename:
                item.removeRows(0, item.rowCount())
                for entry in vault.entries:
                    child = QStandardItem(entry.title)
                    child.setEditable(False)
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

        self._update_statusbar(f"Successfully logged in to {filename} vault")

    def _on_file_selection_changed(self, current: QModelIndex, _: QModelIndex) -> None:
        if not current.isValid():
            return

        if not current.parent().isValid():
            self._on_file_selected(current)
            return

        self._on_entry_selected(current)

    def _on_file_selected(self, current: QModelIndex) -> None:
        filename = current.data()

        if filename not in self._open_vaults:
            self.master_pswd_widget.set_filename(filename)
            self._set_spliter_widget(self.master_pswd_widget)

    def _on_entry_selected(self, current: QModelIndex) -> None:
        entry_title = current.data()
        parent_index = current.parent()
        filename = parent_index.data() if parent_index.isValid() else None

        if filename is not None:
            vault = self._open_vaults.get(filename)
            if vault is not None:
                self.pswd_details_widget.set_vault(vault)
                self.pswd_details_widget.set_entry(entry_title)

        self._set_spliter_widget(self.pswd_details_widget)

    def _close_vault(self, data_vault: DataVault) -> None:
        filename_to_close = self._get_filename_from_data_vault(data_vault)

        if filename_to_close is None:
            return

        self._open_vaults.pop(filename_to_close, None)

        for row in range(self.model.rowCount()):
            item = self.model.item(row)
            if item.text() == filename_to_close:
                item.removeRows(0, item.rowCount())
                break

        self._set_spliter_widget(self.master_pswd_widget)
        self._update_statusbar(f'Vault "{filename_to_close}" was closed')

    def _edit_vault(self, data_vault: DataVault) -> None:
        filename_to_change = self._get_filename_from_data_vault(data_vault)

        file_edit_dialog = FileEditDialog(data_vault)
        if file_edit_dialog.exec() == file_edit_dialog.SAVE:
            old_pswd, new_pswd, entries = file_edit_dialog.get_data()

            new_vault = DataVault(
                vault_uuid=data_vault.vault_uuid,
                revision=data_vault.revision,
                entries=entries,
            )

            try:
                self.vault_service.update_vault(
                    filename_to_change,
                    vault=new_vault,
                    old_password=old_pswd,
                    new_password=new_pswd
                )
                self._load_json_files(self.vault_service.get_path())
                self._update_statusbar(f'Vault "{filename_to_change}" was updated')
            except Exception as exc:
                self._update_statusbar(f"Failed to edit vault: {exc}")


    def _restore_window_settings(self) -> None:
        pos = self._settings.value("window/pos")
        size = self._settings.value("window/size")
        splitter_state = self._settings.value("window/splitter")
        last_path = self._settings.value("vault/last_path")

        if isinstance(pos, QPoint):
            self.move(pos)
        if isinstance(size, QSize):
            self.resize(size)
        if splitter_state:
            self.ui.splitter.restoreState(splitter_state)
        if last_path:
            self._load_path(last_path)

    def _save_window_settings(self) -> None:
        self._settings.setValue("window/pos", self.pos())
        self._settings.setValue("window/size", self.size())
        self._settings.setValue("window/splitter", self.ui.splitter.saveState())
        self._settings.setValue("vault/last_path", self.vault_service.get_path())

    def _get_filename_from_data_vault(self, data_vault: DataVault) -> str | None:
        data_vault_filename = None
        for filename, open_vault in self._open_vaults.items():
            if open_vault.vault_uuid == data_vault.vault_uuid:
                data_vault_filename = filename
                break

        return data_vault_filename

    def _update_statusbar(self, message: str) -> None:
        self.ui.statusbar.showMessage(message, 5000)

    def _set_spliter_widget(self, widget: QWidget) -> None:
        self.ui.splitter.replaceWidget(1, widget)
