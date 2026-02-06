# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'file_edit_dialog.ui'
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

class Ui_FileEditDialog(object):
    def setupUi(self, FileEditDialog):
        if not FileEditDialog.objectName():
            FileEditDialog.setObjectName(u"FileEditDialog")
        FileEditDialog.resize(400, 300)
        self.verticalLayout = QVBoxLayout(FileEditDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.placeholder_widget = QWidget(FileEditDialog)
        self.placeholder_widget.setObjectName(u"placeholder_widget")

        self.verticalLayout.addWidget(self.placeholder_widget)

        self.buttonBox = QDialogButtonBox(FileEditDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Save)
        self.buttonBox.setCenterButtons(True)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(FileEditDialog)
        self.buttonBox.accepted.connect(FileEditDialog.accept)
        self.buttonBox.rejected.connect(FileEditDialog.reject)

        QMetaObject.connectSlotsByName(FileEditDialog)
    # setupUi

    def retranslateUi(self, FileEditDialog):
        FileEditDialog.setWindowTitle(QCoreApplication.translate("FileEditDialog", u"Dialog", None))
    # retranslateUi

