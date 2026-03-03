from pathlib import Path

from PySide6.QtCore import QSettings, QPoint, QSize, QByteArray
from PySide6.QtWidgets import QMainWindow

from vaultapp.generated import Ui_MainWindow
from .pswd_manager_widget import PswdManagerWidget


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self._pswd_manager_widget = PswdManagerWidget()
        self._pswd_manager_widget.update_status_request.connect(self._update_statusbar)

        self.ui.tab_widget.insertTab(0, self._pswd_manager_widget, self._pswd_manager_widget.get_name())

        self._settings = QSettings("VaultApp", "VaultApp")
        self._restore_window_settings()

    def closeEvent(self, event) -> None:
        self._save_settings()
        super().closeEvent(event)

    def _restore_window_settings(self) -> None:
        pos = self._settings.value("window/pos", type=QPoint)
        size = self._settings.value("window/size", type=QSize)
        pswd_manager_path = self._settings.value("pswd_manager/path", defaultValue='', type=str)
        pswd_manager_spliter_ratio = self._settings.value("pswd_manager/spliter_ratio", type=QByteArray)

        if isinstance(pos, QPoint):
            self.move(pos)
        if isinstance(size, QSize):
            self.resize(size)
        if isinstance(pswd_manager_path, str):
            self._pswd_manager_widget.set_path(Path(pswd_manager_path))
        if isinstance(pswd_manager_spliter_ratio, QByteArray):
            self._pswd_manager_widget.set_spliter_ratio(pswd_manager_spliter_ratio)


    def _save_settings(self) -> None:
        self._settings.setValue("window/pos", self.pos())
        self._settings.setValue("window/size", self.size())
        self._settings.setValue("pswd_manager/path", str(self._pswd_manager_widget.get_path()))
        self._settings.setValue("pswd_manager/spliter_ratio", self._pswd_manager_widget.get_spliter_ratio())

    def _update_statusbar(self, message: str) -> None:
        self.ui.statusbar.showMessage(message, 10_000)

