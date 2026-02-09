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
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QPushButton,
    QSizePolicy, QSpacerItem, QStackedWidget, QVBoxLayout,
    QWidget)

class Ui_FileEditDialog(object):
    def setupUi(self, FileEditDialog):
        if not FileEditDialog.objectName():
            FileEditDialog.setObjectName(u"FileEditDialog")
        FileEditDialog.resize(575, 392)
        self.verticalLayout = QVBoxLayout(FileEditDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.stacked_widget = QStackedWidget(FileEditDialog)
        self.stacked_widget.setObjectName(u"stacked_widget")

        self.verticalLayout.addWidget(self.stacked_widget)

        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.button_layout.addItem(self.horizontalSpacer)

        self.save_button = QPushButton(FileEditDialog)
        self.save_button.setObjectName(u"save_button")

        self.button_layout.addWidget(self.save_button)

        self.cancel_button = QPushButton(FileEditDialog)
        self.cancel_button.setObjectName(u"cancel_button")
        self.cancel_button.setBaseSize(QSize(600, 400))

        self.button_layout.addWidget(self.cancel_button)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.button_layout.addItem(self.horizontalSpacer_2)


        self.verticalLayout.addLayout(self.button_layout)


        self.retranslateUi(FileEditDialog)

        self.stacked_widget.setCurrentIndex(-1)


        QMetaObject.connectSlotsByName(FileEditDialog)
    # setupUi

    def retranslateUi(self, FileEditDialog):
        FileEditDialog.setWindowTitle(QCoreApplication.translate("FileEditDialog", u"Dialog", None))
        self.save_button.setText(QCoreApplication.translate("FileEditDialog", u"Save", None))
        self.cancel_button.setText(QCoreApplication.translate("FileEditDialog", u"Cancel", None))
    # retranslateUi

