# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'mouse_movement_widget.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QProgressBar, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_MouseMovementWidget(object):
    def setupUi(self, MouseMovementWidget):
        if not MouseMovementWidget.objectName():
            MouseMovementWidget.setObjectName(u"MouseMovementWidget")
        MouseMovementWidget.resize(702, 445)
        self.verticalLayout = QVBoxLayout(MouseMovementWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.header_mouse_label = QLabel(MouseMovementWidget)
        self.header_mouse_label.setObjectName(u"header_mouse_label")
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        self.header_mouse_label.setFont(font)
        self.header_mouse_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.header_mouse_label)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)

        self.data_progress_bar = QProgressBar(MouseMovementWidget)
        self.data_progress_bar.setObjectName(u"data_progress_bar")
        self.data_progress_bar.setValue(0)
        self.data_progress_bar.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.data_progress_bar)


        self.retranslateUi(MouseMovementWidget)

        QMetaObject.connectSlotsByName(MouseMovementWidget)
    # setupUi

    def retranslateUi(self, MouseMovementWidget):
        MouseMovementWidget.setWindowTitle(QCoreApplication.translate("MouseMovementWidget", u"Form", None))
        self.header_mouse_label.setText(QCoreApplication.translate("MouseMovementWidget", u"Drag mouse in random way", None))
        self.data_progress_bar.setFormat("")
    # retranslateUi

