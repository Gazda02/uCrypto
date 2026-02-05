# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'edit_file_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_edit_file_dialog(object):
    def setupUi(self, edit_file_dialog):
        if not edit_file_dialog.objectName():
            edit_file_dialog.setObjectName(u"edit_file_dialog")
        edit_file_dialog.resize(400, 300)
        self.verticalLayout = QVBoxLayout(edit_file_dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.placeholder_widget = QWidget(edit_file_dialog)
        self.placeholder_widget.setObjectName(u"placeholder_widget")

        self.verticalLayout.addWidget(self.placeholder_widget)

        self.buttonBox = QDialogButtonBox(edit_file_dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Save)
        self.buttonBox.setCenterButtons(True)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(edit_file_dialog)
        self.buttonBox.accepted.connect(edit_file_dialog.accept)
        self.buttonBox.rejected.connect(edit_file_dialog.reject)

        QMetaObject.connectSlotsByName(edit_file_dialog)
    # setupUi

    def retranslateUi(self, edit_file_dialog):
        edit_file_dialog.setWindowTitle(QCoreApplication.translate("edit_file_dialog", u"Dialog", None))
    # retranslateUi

