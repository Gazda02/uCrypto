from pathlib import Path

from PySide6.QtCore import QSettings, QPoint, QSize, QByteArray, QFile, QIODevice
from PySide6.QtGui import QActionGroup
from PySide6.QtWidgets import QMainWindow, QApplication

from vaultapp.generated import Ui_MainWindow
from .pswd_manager.pswd_manager_widget import PswdManagerWidget
from .pswd_generator.pswd_generator_widget import PswdGeneratorWidget
from resources.generated import resources_rc


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self._setup_theme_menu()

        self._pswd_manager_widget = PswdManagerWidget()
        self._pswd_generator_widget = PswdGeneratorWidget()
        self._pswd_manager_widget.update_status_request.connect(self._update_statusbar)

        self.ui.tab_widget.addTab(self._pswd_manager_widget, self._pswd_manager_widget.NAME)
        self.ui.tab_widget.addTab(self._pswd_generator_widget, self._pswd_generator_widget.NAME)

        self.ui.actionSetLightTheme.triggered.connect(lambda: self._apply_theme("light"))
        self.ui.actionSetDarkTheme.triggered.connect(lambda: self._apply_theme("dark"))
        self.ui.actionSetHighContrastTheme.triggered.connect(lambda: self._apply_theme("high_contrast"))

        self._settings = QSettings("VaultApp", "VaultApp")
        self._restore_window_settings()

    def closeEvent(self, event) -> None:
        self._save_settings()
        super().closeEvent(event)

    def _restore_window_settings(self) -> None:
        pos = self._settings.value("window/pos", type=QPoint)
        size = self._settings.value("window/size", type=QSize)
        theme = self._settings.value("window/theme", defaultValue='dark', type=str)
        pswd_manager_path = self._settings.value("pswd_manager/path", defaultValue='', type=str)
        pswd_manager_spliter_ratio = self._settings.value("pswd_manager/spliter_ratio", type=QByteArray)

        if isinstance(pos, QPoint):
            self.move(pos)
        if isinstance(size, QSize):
            self.resize(size)
        if isinstance(theme, str):
            self._apply_theme(theme)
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

    def _setup_theme_menu(self) -> None:
        self._theme_action_group = QActionGroup(self)
        self._theme_action_group.setExclusive(True)

        self._theme_action_group.addAction(self.ui.actionSetLightTheme)
        self._theme_action_group.addAction(self.ui.actionSetDarkTheme)
        self._theme_action_group.addAction(self.ui.actionSetHighContrastTheme)

    def _apply_theme(self, theme: str) -> None:
        app = QApplication.instance()

        if isinstance(app, QApplication):
            app.setStyle("Fusion")
            qss = self._read_qss(":/themes/base.qss") + "\n" + self._read_qss(f":/themes/{theme}.qss")
            app.setStyleSheet(qss)

            self._sync_theme_menu_state(theme)
            self._settings.setValue("window/theme", theme)

    def _sync_theme_menu_state(self, theme: str) -> None:
        if theme == "light":
            self.ui.actionSetLightTheme.setChecked(True)
        elif theme == "high_contrast":
            self.ui.actionSetHighContrastTheme.setChecked(True)
        else:
            self.ui.actionSetDarkTheme.setChecked(True)

    def _read_qss(self, resource_path: str) -> str:
        f = QFile(resource_path)
        if not f.open(QIODevice.ReadOnly | QIODevice.Text):
            print('Cannot open resource file')
            return ""
        try:
            return bytes(f.readAll()).decode("utf-8")
        except Exception:
            print('Could not read QS')
            return ''
            #TODO prawidłowe wyjątki
        finally:
            f.close()

