# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'file_edit_widget.ui'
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
    QLineEdit, QListView, QPushButton, QSizePolicy,
    QSpacerItem, QTextEdit, QVBoxLayout, QWidget)

class Ui_FileEditWidget(object):
    def setupUi(self, FileEditWidget):
        if not FileEditWidget.objectName():
            FileEditWidget.setObjectName(u"FileEditWidget")
        FileEditWidget.resize(800, 650)
        self.gridLayout = QGridLayout(FileEditWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(8, 8, 8, 8)
        self.textEdit = QTextEdit(FileEditWidget)
        self.textEdit.setObjectName(u"textEdit")

        self.gridLayout.addWidget(self.textEdit, 11, 3, 1, 2)

        self.verticalSpacer_3 = QSpacerItem(0, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout.addItem(self.verticalSpacer_3, 5, 3, 1, 1)

        self.header_base_label = QLabel(FileEditWidget)
        self.header_base_label.setObjectName(u"header_base_label")
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        self.header_base_label.setFont(font)
        self.header_base_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.header_base_label, 0, 1, 1, 4)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_4, 14, 3, 1, 1)

        self.url_edit = QLineEdit(FileEditWidget)
        self.url_edit.setObjectName(u"url_edit")

        self.gridLayout.addWidget(self.url_edit, 4, 4, 1, 1)

        self.title_label = QLabel(FileEditWidget)
        self.title_label.setObjectName(u"title_label")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.title_label, 3, 3, 1, 1)

        self.verticalSpacer = QSpacerItem(0, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout.addItem(self.verticalSpacer, 2, 3, 1, 1)

        self.username_label = QLabel(FileEditWidget)
        self.username_label.setObjectName(u"username_label")
        self.username_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.username_label, 6, 3, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 2, 5, 1, 1)

        self.pswd_edit = QLineEdit(FileEditWidget)
        self.pswd_edit.setObjectName(u"pswd_edit")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pswd_edit.sizePolicy().hasHeightForWidth())
        self.pswd_edit.setSizePolicy(sizePolicy)
        self.pswd_edit.setEchoMode(QLineEdit.EchoMode.Password)

        self.gridLayout.addWidget(self.pswd_edit, 7, 4, 1, 1)

        self.title_edit = QLineEdit(FileEditWidget)
        self.title_edit.setObjectName(u"title_edit")
        sizePolicy.setHeightForWidth(self.title_edit.sizePolicy().hasHeightForWidth())
        self.title_edit.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.title_edit, 4, 3, 1, 1)

        self.username_edit = QLineEdit(FileEditWidget)
        self.username_edit.setObjectName(u"username_edit")
        sizePolicy.setHeightForWidth(self.username_edit.sizePolicy().hasHeightForWidth())
        self.username_edit.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.username_edit, 7, 3, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer, 2, 0, 1, 1)

        self.url_label = QLabel(FileEditWidget)
        self.url_label.setObjectName(u"url_label")
        self.url_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.url_label, 3, 4, 1, 1)

        self.notes_label = QLabel(FileEditWidget)
        self.notes_label.setObjectName(u"notes_label")
        self.notes_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.notes_label, 10, 3, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_3, 2, 2, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(0, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout.addItem(self.verticalSpacer_2, 9, 3, 1, 1)

        self.clear_button = QPushButton(FileEditWidget)
        self.clear_button.setObjectName(u"clear_button")

        self.gridLayout.addWidget(self.clear_button, 13, 4, 1, 1)

        self.entry_layout = QVBoxLayout()
        self.entry_layout.setObjectName(u"entry_layout")
        self.entry_list = QListView(FileEditWidget)
        self.entry_list.setObjectName(u"entry_list")

        self.entry_layout.addWidget(self.entry_list)

        self.delete_button = QPushButton(FileEditWidget)
        self.delete_button.setObjectName(u"delete_button")
        self.delete_button.setEnabled(False)

        self.entry_layout.addWidget(self.delete_button)


        self.gridLayout.addLayout(self.entry_layout, 3, 1, 11, 1)

        self.add_button = QPushButton(FileEditWidget)
        self.add_button.setObjectName(u"add_button")

        self.gridLayout.addWidget(self.add_button, 13, 3, 1, 1)

        self.show_pswd_check_box = QCheckBox(FileEditWidget)
        self.show_pswd_check_box.setObjectName(u"show_pswd_check_box")
        self.show_pswd_check_box.setLayoutDirection(Qt.LayoutDirection.LeftToRight)

        self.gridLayout.addWidget(self.show_pswd_check_box, 7, 5, 1, 1)

        self.generate_button = QPushButton(FileEditWidget)
        self.generate_button.setObjectName(u"generate_button")
        self.generate_button.setEnabled(True)
        self.generate_button.setMaximumSize(QSize(16777215, 40))

        self.gridLayout.addWidget(self.generate_button, 8, 4, 1, 1)

        self.pswd_label = QLabel(FileEditWidget)
        self.pswd_label.setObjectName(u"pswd_label")
        self.pswd_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.pswd_label, 6, 4, 1, 1)

        QWidget.setTabOrder(self.title_edit, self.url_edit)
        QWidget.setTabOrder(self.url_edit, self.username_edit)
        QWidget.setTabOrder(self.username_edit, self.pswd_edit)
        QWidget.setTabOrder(self.pswd_edit, self.textEdit)
        QWidget.setTabOrder(self.textEdit, self.entry_list)

        self.retranslateUi(FileEditWidget)

        QMetaObject.connectSlotsByName(FileEditWidget)
    # setupUi

    def retranslateUi(self, FileEditWidget):
        FileEditWidget.setWindowTitle(QCoreApplication.translate("FileEditWidget", u"Form", None))
        self.header_base_label.setText(QCoreApplication.translate("FileEditWidget", u"Edit entries", None))
        self.title_label.setText(QCoreApplication.translate("FileEditWidget", u"Title", None))
        self.username_label.setText(QCoreApplication.translate("FileEditWidget", u"Username", None))
        self.url_label.setText(QCoreApplication.translate("FileEditWidget", u"URL", None))
        self.notes_label.setText(QCoreApplication.translate("FileEditWidget", u"Notes", None))
        self.clear_button.setText(QCoreApplication.translate("FileEditWidget", u"Clear", None))
        self.clear_button.setProperty(u"variant", QCoreApplication.translate("FileEditWidget", u"secondary", None))
        self.delete_button.setText(QCoreApplication.translate("FileEditWidget", u"Delete entry", None))
        self.delete_button.setProperty(u"variant", QCoreApplication.translate("FileEditWidget", u"danger", None))
        self.add_button.setText(QCoreApplication.translate("FileEditWidget", u"Add", None))
        self.add_button.setProperty(u"variant", QCoreApplication.translate("FileEditWidget", u"primary", None))
        self.show_pswd_check_box.setText(QCoreApplication.translate("FileEditWidget", u"show", None))
        self.generate_button.setText(QCoreApplication.translate("FileEditWidget", u"Generate", None))
        self.generate_button.setProperty(u"variant", QCoreApplication.translate("FileEditWidget", u"secondary", None))
        self.pswd_label.setText(QCoreApplication.translate("FileEditWidget", u"Password", None))
    # retranslateUi

