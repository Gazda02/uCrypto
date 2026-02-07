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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_MasterPswdWidget(object):
    def setupUi(self, MasterPswdWidget):
        if not MasterPswdWidget.objectName():
            MasterPswdWidget.setObjectName(u"MasterPswdWidget")
        MasterPswdWidget.resize(462, 431)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MasterPswdWidget.sizePolicy().hasHeightForWidth())
        MasterPswdWidget.setSizePolicy(sizePolicy)
        self.verticalLayout = QVBoxLayout(MasterPswdWidget)
        self.verticalLayout.setSpacing(12)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.grid_layout = QGridLayout()
        self.grid_layout.setObjectName(u"grid_layout")
        self.login_label = QLabel(MasterPswdWidget)
        self.login_label.setObjectName(u"login_label")
        self.login_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_layout.addWidget(self.login_label, 0, 2, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(40, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.grid_layout.addItem(self.horizontalSpacer_3, 0, 1, 1, 1)

        self.password_edit = QLineEdit(MasterPswdWidget)
        self.password_edit.setObjectName(u"password_edit")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.password_edit.sizePolicy().hasHeightForWidth())
        self.password_edit.setSizePolicy(sizePolicy1)
        self.password_edit.setMinimumSize(QSize(100, 0))
        self.password_edit.setMaximumSize(QSize(200, 16777215))
        self.password_edit.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.password_edit.setAutoFillBackground(False)
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)

        self.grid_layout.addWidget(self.password_edit, 1, 2, 1, 1)

        self.show_pswd_check_box = QCheckBox(MasterPswdWidget)
        self.show_pswd_check_box.setObjectName(u"show_pswd_check_box")
        self.show_pswd_check_box.setTristate(False)

        self.grid_layout.addWidget(self.show_pswd_check_box, 1, 3, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 1, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.grid_layout.addItem(self.horizontalSpacer, 0, 3, 1, 1)

        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.login_button = QPushButton(MasterPswdWidget)
        self.login_button.setObjectName(u"login_button")
        self.login_button.setEnabled(False)
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.login_button.sizePolicy().hasHeightForWidth())
        self.login_button.setSizePolicy(sizePolicy2)

        self.button_layout.addWidget(self.login_button)


        self.grid_layout.addLayout(self.button_layout, 2, 2, 1, 1)


        self.verticalLayout.addLayout(self.grid_layout)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)


        self.retranslateUi(MasterPswdWidget)

        QMetaObject.connectSlotsByName(MasterPswdWidget)
    # setupUi

    def retranslateUi(self, MasterPswdWidget):
        MasterPswdWidget.setWindowTitle(QCoreApplication.translate("MasterPswdWidget", u"Form", None))
        self.login_label.setText(QCoreApplication.translate("MasterPswdWidget", u"Type your master password", None))
        self.show_pswd_check_box.setText(QCoreApplication.translate("MasterPswdWidget", u"show", None))
        self.login_button.setText(QCoreApplication.translate("MasterPswdWidget", u"Login", None))
    # retranslateUi

