from PySide6.QtWidgets import QMainWindow
from vaultapp.generated.ui_main_window import Ui_MainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # przykład: reakcja na kliknięcie przycisku z Designera
        self.ui.pushButtonHello.clicked.connect(self.on_hello_clicked)

    def on_hello_clicked(self):
        self.setWindowTitle("Hello from PySide6!")