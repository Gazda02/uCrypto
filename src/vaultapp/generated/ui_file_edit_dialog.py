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
from PySide6.QtWidgets import (QApplication, QCheckBox, QDialog, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QStackedWidget, QVBoxLayout,
    QWidget)

class Ui_FileEditDialog(object):
    def setupUi(self, FileEditDialog):
        if not FileEditDialog.objectName():
            FileEditDialog.setObjectName(u"FileEditDialog")
        FileEditDialog.resize(772, 454)
        self.verticalLayout = QVBoxLayout(FileEditDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(8, 8, 8, 8)
        self.stacked_widget = QStackedWidget(FileEditDialog)
        self.stacked_widget.setObjectName(u"stacked_widget")
        self.pswd_change_page = QWidget()
        self.pswd_change_page.setObjectName(u"pswd_change_page")
        self.gridLayout = QGridLayout(self.pswd_change_page)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(8, 8, 8, 8)
        self.verticalSpacer_3 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout.addItem(self.verticalSpacer_3, 4, 1, 1, 1)

        self.show_new_pswd_check_box = QCheckBox(self.pswd_change_page)
        self.show_new_pswd_check_box.setObjectName(u"show_new_pswd_check_box")

        self.gridLayout.addWidget(self.show_new_pswd_check_box, 6, 2, 1, 1)

        self.header_label = QLabel(self.pswd_change_page)
        self.header_label.setObjectName(u"header_label")
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        self.header_label.setFont(font)
        self.header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.header_label, 0, 1, 1, 1)

        self.old_master_pswd_label = QLabel(self.pswd_change_page)
        self.old_master_pswd_label.setObjectName(u"old_master_pswd_label")

        self.gridLayout.addWidget(self.old_master_pswd_label, 2, 1, 1, 1)

        self.new_master_pswd_label = QLabel(self.pswd_change_page)
        self.new_master_pswd_label.setObjectName(u"new_master_pswd_label")

        self.gridLayout.addWidget(self.new_master_pswd_label, 5, 1, 1, 1)

        self.show_old_pswd_check_box = QCheckBox(self.pswd_change_page)
        self.show_old_pswd_check_box.setObjectName(u"show_old_pswd_check_box")

        self.gridLayout.addWidget(self.show_old_pswd_check_box, 3, 2, 1, 1)

        self.new_master_pswd_edit = QLineEdit(self.pswd_change_page)
        self.new_master_pswd_edit.setObjectName(u"new_master_pswd_edit")
        self.new_master_pswd_edit.setMaximumSize(QSize(200, 16777215))
        self.new_master_pswd_edit.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout.addWidget(self.new_master_pswd_edit, 6, 1, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer, 7, 1, 1, 1)

        self.old_master_pswd_edit = QLineEdit(self.pswd_change_page)
        self.old_master_pswd_edit.setObjectName(u"old_master_pswd_edit")
        self.old_master_pswd_edit.setMaximumSize(QSize(200, 16777215))
        self.old_master_pswd_edit.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout.addWidget(self.old_master_pswd_edit, 3, 1, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_2, 1, 1, 1, 1)

        self.info_lable = QLabel(self.pswd_change_page)
        self.info_lable.setObjectName(u"info_lable")
        self.info_lable.setWordWrap(True)

        self.gridLayout.addWidget(self.info_lable, 8, 0, 1, 4)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_4, 2, 2, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_3, 2, 0, 1, 1)

        self.stacked_widget.addWidget(self.pswd_change_page)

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

        self.stacked_widget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(FileEditDialog)
    # setupUi

    def retranslateUi(self, FileEditDialog):
        FileEditDialog.setWindowTitle(QCoreApplication.translate("FileEditDialog", u"Dialog", None))
        self.show_new_pswd_check_box.setText(QCoreApplication.translate("FileEditDialog", u"show", None))
        self.header_label.setText(QCoreApplication.translate("FileEditDialog", u"Change master password", None))
        self.old_master_pswd_label.setText(QCoreApplication.translate("FileEditDialog", u"Old master password", None))
        self.new_master_pswd_label.setText(QCoreApplication.translate("FileEditDialog", u"New master password", None))
        self.show_old_pswd_check_box.setText(QCoreApplication.translate("FileEditDialog", u"show", None))
        self.info_lable.setText(QCoreApplication.translate("FileEditDialog", u"If you don't want to change master password on this vault, leave \"New master password\" empty", None))
        self.save_button.setText(QCoreApplication.translate("FileEditDialog", u"Save", None))
        self.save_button.setProperty(u"variant", QCoreApplication.translate("FileEditDialog", u"primary", None))
        self.cancel_button.setText(QCoreApplication.translate("FileEditDialog", u"Cancel", None))
        self.cancel_button.setProperty(u"variant", QCoreApplication.translate("FileEditDialog", u"secondary", None))
    # retranslateUi

