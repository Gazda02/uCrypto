from typing import Optional

from PySide6.QtCore import Signal
from PySide6.QtGui import QGuiApplication, QCloseEvent
from PySide6.QtWidgets import QWidget

from vaultapp.generated import Ui_PswdGeneratortWidget
from vaultapp.models import EntropyResult
from vaultapp.services import PswdGeneratorService
from vaultapp.ui.utils import MouseMovementWidget


class PswdGeneratorWidget(QWidget):
    NAME = 'Password Generator'
    PASSWORD_GENERATED = Signal(str)

    def __init__(self, parent: Optional[QWidget] = None, *, as_popup: bool = False) -> None:
        super().__init__(parent)
        self.ui = Ui_PswdGeneratortWidget()
        self.ui.setupUi(self)

        self._pswd_len: int = 0
        self._pswd_salt: Optional[bytes] = None
        self._pswd_chars: dict[str, bool]
        self._password: str = ''

        self._pswd_generator_service = PswdGeneratorService()
        
        self._mouse_movement_widget = MouseMovementWidget()

        self.ui.stackedWidget.setCurrentIndex(0)
        self.ui.stackedWidget.insertWidget(1, self._mouse_movement_widget)

        self.ui.pswd_lenght_edit.setText(str(self.ui.pswd_lenght_slider.value()))

        self.ui.generate_button.clicked.connect(self._generate_button_clicked)
        self._mouse_movement_widget.entropy_ready.connect(self._entropy_ready)
        self.ui.pswd_lenght_slider.valueChanged.connect(
            lambda v: self.ui.pswd_lenght_edit.setText(str(v))
        )

        if as_popup:
            self.ui.action_button.setText('Use this')
            self.ui.action_button.clicked.connect(self._use_this_button_clicked)
        else:
            self.ui.action_button.setText('Copy')
            self.ui.action_button.clicked.connect(self._copy_button_clicked)


    def _copy_button_clicked(self) -> None:
        QGuiApplication.clipboard().setText(self.ui.pswd_edit.text())

    def _use_this_button_clicked(self) -> None:
        if self._password:
            self.PASSWORD_GENERATED.emit(self._password)

    def _generate_button_clicked(self) -> None:
        self._collect_params()
        self._collect_salt()
        generated = self._pswd_generator_service.generate_password(self._pswd_len, self._pswd_chars, self._pswd_salt)
        self.ui.pswd_edit.setText(generated)
        self._password = generated

    def _collect_params(self) -> None:
        try:
            self._pswd_len = int(self.ui.pswd_lenght_edit.text())
        except ValueError:
            #TODO: sensowny error
            pass
        self._pswd_chars = dict(
            upper_case=self.ui.uppercase_checkBox.isChecked(),
            lower_case=self.ui.lowercase_checkBox.isChecked(),
            numbers=self.ui.numbers_checkBox.isChecked(),
            symbols=self.ui.symbols_checkBox.isChecked(),
        )

    def _collect_salt(self) -> None:
        if self.ui.system_radioButton.isChecked():
            self._pswd_salt = None
            return

        if self.ui.mouse_radioButton.isChecked() and self._pswd_salt is not None:
            return

        self.ui.stackedWidget.setCurrentIndex(1)
        self._mouse_movement_widget.start_collection()

    def _entropy_ready(self, result: EntropyResult) -> None:
        self._pswd_salt = result.data
        self.ui.stackedWidget.setCurrentIndex(0)
