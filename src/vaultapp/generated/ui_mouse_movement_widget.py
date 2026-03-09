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

class Ui_mouse_movement_widget(object):
    def setupUi(self, mouse_movement_widget):
        if not mouse_movement_widget.objectName():
            mouse_movement_widget.setObjectName(u"mouse_movement_widget")
        mouse_movement_widget.resize(702, 445)
        self.verticalLayout = QVBoxLayout(mouse_movement_widget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.header_mouse_label = QLabel(mouse_movement_widget)
        self.header_mouse_label.setObjectName(u"header_mouse_label")
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        self.header_mouse_label.setFont(font)
        self.header_mouse_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.header_mouse_label)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)

        self.data_progress_bar = QProgressBar(mouse_movement_widget)
        self.data_progress_bar.setObjectName(u"data_progress_bar")
        self.data_progress_bar.setValue(0)
        self.data_progress_bar.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.data_progress_bar)


        self.retranslateUi(mouse_movement_widget)

        QMetaObject.connectSlotsByName(mouse_movement_widget)
    # setupUi

    def retranslateUi(self, mouse_movement_widget):
        mouse_movement_widget.setWindowTitle(QCoreApplication.translate("mouse_movement_widget", u"Form", None))
        self.header_mouse_label.setText(QCoreApplication.translate("mouse_movement_widget", u"Drag mouse in random way", None))
        self.data_progress_bar.setFormat("")
    # retranslateUi

