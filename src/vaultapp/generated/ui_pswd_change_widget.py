# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pswd_change_widget.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGridLayout, QLabel,
    QLineEdit, QSizePolicy, QSpacerItem, QWidget)

class Ui_PswdChangeWidget(object):
    def setupUi(self, PswdChangeWidget):
        if not PswdChangeWidget.objectName():
            PswdChangeWidget.setObjectName(u"PswdChangeWidget")
        PswdChangeWidget.resize(574, 391)
        self.gridLayout = QGridLayout(PswdChangeWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.old_master_pswd_label = QLabel(PswdChangeWidget)
        self.old_master_pswd_label.setObjectName(u"old_master_pswd_label")

        self.gridLayout.addWidget(self.old_master_pswd_label, 2, 1, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_2, 1, 1, 1, 1)

        self.verticalSpacer_3 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout.addItem(self.verticalSpacer_3, 4, 1, 1, 1)

        self.old_master_pswd_edit = QLineEdit(PswdChangeWidget)
        self.old_master_pswd_edit.setObjectName(u"old_master_pswd_edit")
        self.old_master_pswd_edit.setMaximumSize(QSize(200, 16777215))
        self.old_master_pswd_edit.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout.addWidget(self.old_master_pswd_edit, 3, 1, 1, 1)

        self.info_lable = QLabel(PswdChangeWidget)
        self.info_lable.setObjectName(u"info_lable")
        self.info_lable.setWordWrap(True)

        self.gridLayout.addWidget(self.info_lable, 8, 0, 1, 3)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 2, 2, 1, 1)

        self.show_old_pswd_check_box = QCheckBox(PswdChangeWidget)
        self.show_old_pswd_check_box.setObjectName(u"show_old_pswd_check_box")

        self.gridLayout.addWidget(self.show_old_pswd_check_box, 3, 2, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer, 2, 0, 1, 1)

        self.new_master_pswd_edit = QLineEdit(PswdChangeWidget)
        self.new_master_pswd_edit.setObjectName(u"new_master_pswd_edit")
        self.new_master_pswd_edit.setMaximumSize(QSize(200, 16777215))
        self.new_master_pswd_edit.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout.addWidget(self.new_master_pswd_edit, 6, 1, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer, 7, 0, 1, 1)

        self.show_new_pswd_check_box = QCheckBox(PswdChangeWidget)
        self.show_new_pswd_check_box.setObjectName(u"show_new_pswd_check_box")

        self.gridLayout.addWidget(self.show_new_pswd_check_box, 6, 2, 1, 1)

        self.new_master_pswd_label = QLabel(PswdChangeWidget)
        self.new_master_pswd_label.setObjectName(u"new_master_pswd_label")

        self.gridLayout.addWidget(self.new_master_pswd_label, 5, 1, 1, 1)

        self.header_label = QLabel(PswdChangeWidget)
        self.header_label.setObjectName(u"header_label")
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        self.header_label.setFont(font)
        self.header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.header_label, 0, 0, 1, 3)


        self.retranslateUi(PswdChangeWidget)

        QMetaObject.connectSlotsByName(PswdChangeWidget)
    # setupUi

    def retranslateUi(self, PswdChangeWidget):
        PswdChangeWidget.setWindowTitle(QCoreApplication.translate("PswdChangeWidget", u"Form", None))
        self.old_master_pswd_label.setText(QCoreApplication.translate("PswdChangeWidget", u"Old master password", None))
        self.info_lable.setText(QCoreApplication.translate("PswdChangeWidget", u"If you don't want to change master password on this vault, leave \"New master password\" empty", None))
        self.show_old_pswd_check_box.setText(QCoreApplication.translate("PswdChangeWidget", u"show", None))
        self.show_new_pswd_check_box.setText(QCoreApplication.translate("PswdChangeWidget", u"show", None))
        self.new_master_pswd_label.setText(QCoreApplication.translate("PswdChangeWidget", u"New master password", None))
        self.header_label.setText(QCoreApplication.translate("PswdChangeWidget", u"Change master password", None))
    # retranslateUi

