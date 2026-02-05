# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'master_pswd_widget.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_master_pswd_widget(object):
    def setupUi(self, master_pswd_widget):
        if not master_pswd_widget.objectName():
            master_pswd_widget.setObjectName(u"master_pswd_widget")
        master_pswd_widget.resize(400, 481)
        self.verticalLayout = QVBoxLayout(master_pswd_widget)
        self.verticalLayout.setSpacing(12)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.login_label = QLabel(master_pswd_widget)
        self.login_label.setObjectName(u"login_label")
        self.login_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.login_label)

        self.edit_layout = QHBoxLayout()
        self.edit_layout.setObjectName(u"edit_layout")
        self.password_edit = QLineEdit(master_pswd_widget)
        self.password_edit.setObjectName(u"password_edit")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.password_edit.sizePolicy().hasHeightForWidth())
        self.password_edit.setSizePolicy(sizePolicy)
        self.password_edit.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.password_edit.setAutoFillBackground(False)

        self.edit_layout.addWidget(self.password_edit)


        self.verticalLayout.addLayout(self.edit_layout)

        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.login_button = QPushButton(master_pswd_widget)
        self.login_button.setObjectName(u"login_button")
        sizePolicy.setHeightForWidth(self.login_button.sizePolicy().hasHeightForWidth())
        self.login_button.setSizePolicy(sizePolicy)

        self.button_layout.addWidget(self.login_button)


        self.verticalLayout.addLayout(self.button_layout)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)


        self.retranslateUi(master_pswd_widget)

        QMetaObject.connectSlotsByName(master_pswd_widget)
    # setupUi

    def retranslateUi(self, master_pswd_widget):
        master_pswd_widget.setWindowTitle(QCoreApplication.translate("master_pswd_widget", u"Form", None))
        self.login_label.setText(QCoreApplication.translate("master_pswd_widget", u"Type your master password", None))
        self.login_button.setText(QCoreApplication.translate("master_pswd_widget", u"Login", None))
    # retranslateUi

