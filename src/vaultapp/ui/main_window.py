from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QMainWindow
from PySide6.QtGui import QStandardItem, QStandardItemModel

from vaultapp.generated import Ui_MainWindow
from vaultapp.ui.file_new_dialog import FileNewDialog


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.path: Path | None = None

        self.model = QStandardItemModel(self)
        self.model.setHorizontalHeaderLabels(["Vault files"])
        self.ui.file_tree_view.setModel(self.model)

        self.ui.select_folder_button.clicked.connect(self._select_folder)
        self.ui.add_file_button.clicked.connect(self._open_new_file_dialog)

    def _select_folder(self) -> None:
        folder = QFileDialog.getExistingDirectory(
            self,
            "Select vault folder",
        )
        if not folder:
            return

        self.path = Path(folder)
        self.ui.add_file_button.setEnabled(True)
        self._load_json_files(self.path)

    def _load_json_files(self, folder: Path) -> None:
        self.model.removeRows(0, self.model.rowCount())

        count = 0
        for path in sorted(folder.glob("*.json")):
            item = QStandardItem(path.name)
            item.setEditable(False)
            self.model.appendRow(item)
            count += 1

        if count:
            self.ui.statusbar.showMessage(f"Successfully loaded {count} file(s)", 5000)
        else:
            self.ui.statusbar.showMessage(f"No files found", 5000)

    def _open_new_file_dialog(self) -> None:
        if self.path is None:
            self.ui.statusbar.showMessage("Select a folder first", 5000)
            return

        dialog = FileNewDialog(self.path, None)
        if dialog.exec_():
            self._load_json_files(self.path)