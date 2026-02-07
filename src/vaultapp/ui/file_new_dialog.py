from __future__ import annotations

import random
from datetime import datetime

from PySide6.QtWidgets import QDialog, QMessageBox, QLineEdit

from vaultapp.generated import Ui_FileNewDialog
from vaultapp.models import DataVault
from vaultapp.services.vault_service import VaultService
from vaultapp.ui.file_edit_widget import FileEditWidget
from vaultapp.crypto.mouse_entropy import MouseEntropyCollector


class FileNewDialog(QDialog):
    def __init__(self, vault_service: VaultService, parent=None) -> None:
        super().__init__(parent)
        self.vault_service = vault_service

        self.ui = Ui_FileNewDialog()
        self.ui.setupUi(self)

        self._entropy_done = False
        self._entropy = MouseEntropyCollector(parent=self)
        self._entropy.progress_changed.connect(self.ui.progress_bar.setValue)
        self._entropy.entropy_ready.connect(self._on_entropy_ready)

        # zawsze startujemy od page 0
        self.ui.stackedWidget.setCurrentIndex(0)

        # podmiana page 1 na FileEditWidget
        self._file_edit_widget = FileEditWidget(self)
        self._replace_page(1, self._file_edit_widget)

        self.ui.time_cost_edit.setText(str(self.ui.time_cost_slider.value()))
        self.ui.memory_cost_edit.setText(str(self.ui.memory_cost_slider.value()))
        self.ui.parallelism_edit.setText(str(self.ui.parallelism_slider.value()))

        self._connect_signals()
        self._update_buttons()

    def _connect_signals(self) -> None:
        self.ui.prev_button.clicked.connect(self._on_prev)
        self.ui.next_button.clicked.connect(self._on_next)

        self.ui.encrypt_button.clicked.connect(self._on_encrypt_clicked)

        self.ui.file_name_edit.textChanged.connect(self._update_buttons)
        self.ui.master_pswd_edit.textChanged.connect(self._update_buttons)

        self.ui.show_pswd_check_box.stateChanged.connect(self._show_password)

        self.ui.time_cost_slider.valueChanged.connect(
            lambda v: self.ui.time_cost_edit.setText(str(v))
        )
        self.ui.memory_cost_slider.valueChanged.connect(
            lambda v: self.ui.memory_cost_edit.setText(str(v))
        )
        self.ui.parallelism_slider.valueChanged.connect(
            lambda v: self.ui.parallelism_edit.setText(str(v))
        )

    def _replace_page(self, index: int, widget) -> None:
        old = self.ui.stackedWidget.widget(index)
        self.ui.stackedWidget.removeWidget(old)
        old.deleteLater()

        self.ui.stackedWidget.insertWidget(index, widget)

    def _update_buttons(self) -> None:
        page = self.ui.stackedWidget.currentIndex()

        if page == 0:
            filled = bool(self.ui.file_name_edit.text().strip()) and bool(
                self.ui.master_pswd_edit.text().strip()
            )
            self.ui.prev_button.setEnabled(False)
            self.ui.next_button.setEnabled(filled)

        elif page == 1:
            self.ui.prev_button.setEnabled(True)
            self.ui.next_button.setEnabled(True)

        elif page == 5:
            self.ui.prev_button.setEnabled(True)
            self.ui.next_button.setEnabled(self._entropy_done)

        elif page == 6:
            self.ui.prev_button.setEnabled(True)
            self.ui.next_button.setEnabled(False)

        else:
            self.ui.prev_button.setEnabled(True)
            self.ui.next_button.setEnabled(True)

    def _on_prev(self) -> None:
        current = self.ui.stackedWidget.currentIndex()

        if current == 4 and not self.ui.custom_radio_button.isChecked():
            self.ui.stackedWidget.setCurrentIndex(2)

        elif current == 5 and self._entropy.is_running():
            self._entropy.stop()

        elif current == 6 and self.ui.by_system_radio_button.isChecked():
            self.ui.stackedWidget.setCurrentIndex(4)

        elif current > 0:
            self.ui.stackedWidget.setCurrentIndex(current - 1)

        self._update_buttons()

    def _on_next(self) -> None:
        current = self.ui.stackedWidget.currentIndex()

        if current == 2:
            if self.ui.custom_radio_button.isChecked():
                self.ui.stackedWidget.setCurrentIndex(3)
            else:
                self.ui.stackedWidget.setCurrentIndex(4)

        elif current == 4:
            if self.ui.by_system_radio_button.isChecked():
                self.ui.stackedWidget.setCurrentIndex(6)
            else:
                self.ui.stackedWidget.setCurrentIndex(5)
                self._enter_mouse_entropy_page()

        else:
            self.ui.stackedWidget.setCurrentIndex(current + 1)

        self._update_buttons()

    def _show_password(self) -> None:
        self.ui.master_pswd_edit.setEchoMode(
            QLineEdit.EchoMode.Normal if self.ui.show_pswd_check_box.isChecked() else QLineEdit.EchoMode.Password
        )

    def _enter_mouse_entropy_page(self) -> None:
        self._entropy_done = False
        self.ui.progress_bar.setValue(0)
        self._entropy.start(self.ui.mouse_generation_page)
        self._update_buttons()

    def _on_entropy_ready(self, result) -> None:
        self._mouse_entropy = result.data
        self._entropy_done = True
        self._update_buttons()

    def _on_encrypt_clicked(self) -> None:
        self.ui.encrypt_progress_bar.setValue(0)

        entries = self._file_edit_widget.get_entry_list()

        vault = DataVault(
            revision=1,
            updated_at=str(datetime.now()),
            entries=entries,
        )

        self.ui.encrypt_progress_bar.setValue(random.randint(40, 70))

        try:
            self._save_vault(vault)
        except Exception as exc:
            self._handle_save_error(exc)
            return

        self.ui.encrypt_progress_bar.setValue(100)

    def _save_vault(
        self,
        vault: DataVault,
    ) -> None:
        filename = self.ui.file_name_edit.text().strip()
        password = self.ui.master_pswd_edit.text()

        salt = None if self.ui.by_system_radio_button.isChecked() else self._mouse_entropy

        if self.ui.custom_radio_button.isChecked():
            time_cost = int(self.ui.time_cost_edit.text())
            memory_cost = int(self.ui.memory_cost_edit.text()) * 1_000
            parallelism = int(self.ui.parallelism_edit.text())

            self.vault_service.save_vault_with_params(
                filename,
                vault=vault,
                password=password,
                salt=salt,
                time_cost=time_cost,
                memory_cost=memory_cost,
                parallelism=parallelism,
            )
            return

        profile = self._selected_profile()
        self.vault_service.save_vault_with_profile(
            filename,
            vault=vault,
            password=password,
            salt=salt,
            profile=profile,
        )

    def _handle_save_error(self, exc: Exception) -> None:
        QMessageBox.warning(
            self,
            "Save error",
            f"Failed to save vault:\n{exc}",
        )

    def _selected_profile(self) -> str:
        checked = self.ui.parameters_button_group.checkedButton()
        if not checked:
            return 'None'

        return checked.objectName().split('_')[0]


