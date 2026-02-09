from PySide6.QtCore import QSettings, QPoint, QSize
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

        self._settings = QSettings(QSettings.Format.IniFormat, QSettings.Scope.UserScope, "VaultApp", "VaultApp")
        self._restore_window_settings()

    def closeEvent(self, event) -> None:
        self._get_settings()
        self._save_settings()
        super().closeEvent(event)

    def _restore_window_settings(self) -> None:
        pos = self._settings.value("window/pos")
        size = self._settings.value("window/size")

        if isinstance(pos, QPoint):
            self.move(pos)
        if isinstance(size, QSize):
            self.resize(size)


    def _save_settings(self) -> None:
        self._settings.setValue("window/pos", self.pos())
        self._settings.setValue("window/size", self.size())

    def _update_statusbar(self, message: str) -> None:
        self.ui.statusbar.showMessage(message, 10_000)

