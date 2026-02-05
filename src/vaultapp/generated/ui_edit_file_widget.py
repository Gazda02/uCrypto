# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'edit_file_widget.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QLineEdit,
    QListView, QPushButton, QSizePolicy, QSpacerItem,
    QTextEdit, QVBoxLayout, QWidget)

class Ui_edit_file_widget(object):
    def setupUi(self, edit_file_widget):
        if not edit_file_widget.objectName():
            edit_file_widget.setObjectName(u"edit_file_widget")
        edit_file_widget.resize(612, 403)
        self.gridLayout = QGridLayout(edit_file_widget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 2, 5, 1, 1)

        self.pswd_edit = QLineEdit(edit_file_widget)
        self.pswd_edit.setObjectName(u"pswd_edit")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pswd_edit.sizePolicy().hasHeightForWidth())
        self.pswd_edit.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.pswd_edit, 7, 4, 1, 1)

        self.entry_layout = QVBoxLayout()
        self.entry_layout.setObjectName(u"entry_layout")
        self.entry_label = QLabel(edit_file_widget)
        self.entry_label.setObjectName(u"entry_label")

        self.entry_layout.addWidget(self.entry_label)

        self.entry_list = QListView(edit_file_widget)
        self.entry_list.setObjectName(u"entry_list")

        self.entry_layout.addWidget(self.entry_list)

        self.add_new_entry = QPushButton(edit_file_widget)
        self.add_new_entry.setObjectName(u"add_new_entry")

        self.entry_layout.addWidget(self.add_new_entry)


        self.gridLayout.addLayout(self.entry_layout, 3, 1, 8, 1)

        self.title_edit = QLineEdit(edit_file_widget)
        self.title_edit.setObjectName(u"title_edit")
        sizePolicy.setHeightForWidth(self.title_edit.sizePolicy().hasHeightForWidth())
        self.title_edit.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.title_edit, 4, 3, 1, 1)

        self.url_edit = QLineEdit(edit_file_widget)
        self.url_edit.setObjectName(u"url_edit")

        self.gridLayout.addWidget(self.url_edit, 4, 4, 1, 1)

        self.pswd_label = QLabel(edit_file_widget)
        self.pswd_label.setObjectName(u"pswd_label")
        self.pswd_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.pswd_label, 6, 4, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer, 2, 0, 1, 1)

        self.username_edit = QLineEdit(edit_file_widget)
        self.username_edit.setObjectName(u"username_edit")
        sizePolicy.setHeightForWidth(self.username_edit.sizePolicy().hasHeightForWidth())
        self.username_edit.setSizePolicy(sizePolicy)

        self.gridLayout.addWidget(self.username_edit, 7, 3, 1, 1)

        self.textEdit = QTextEdit(edit_file_widget)
        self.textEdit.setObjectName(u"textEdit")

        self.gridLayout.addWidget(self.textEdit, 10, 3, 1, 2)

        self.notes_label = QLabel(edit_file_widget)
        self.notes_label.setObjectName(u"notes_label")
        self.notes_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.notes_label, 9, 3, 1, 1)

        self.username_label = QLabel(edit_file_widget)
        self.username_label.setObjectName(u"username_label")
        self.username_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.username_label, 6, 3, 1, 1)

        self.title_label = QLabel(edit_file_widget)
        self.title_label.setObjectName(u"title_label")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.title_label, 3, 3, 1, 1)

        self.verticalSpacer = QSpacerItem(0, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout.addItem(self.verticalSpacer, 2, 3, 1, 1)

        self.verticalSpacer_3 = QSpacerItem(0, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout.addItem(self.verticalSpacer_3, 5, 3, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(0, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout.addItem(self.verticalSpacer_2, 8, 3, 1, 1)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_4, 11, 3, 1, 1)

        self.header_base_label = QLabel(edit_file_widget)
        self.header_base_label.setObjectName(u"header_base_label")
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        self.header_base_label.setFont(font)
        self.header_base_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.header_base_label, 0, 1, 1, 4)

        self.url_label = QLabel(edit_file_widget)
        self.url_label.setObjectName(u"url_label")
        self.url_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout.addWidget(self.url_label, 3, 4, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_3, 2, 2, 1, 1)


        self.retranslateUi(edit_file_widget)

        QMetaObject.connectSlotsByName(edit_file_widget)
    # setupUi

    def retranslateUi(self, edit_file_widget):
        edit_file_widget.setWindowTitle(QCoreApplication.translate("edit_file_widget", u"Form", None))
        self.entry_label.setText(QCoreApplication.translate("edit_file_widget", u"Entrys", None))
        self.add_new_entry.setText(QCoreApplication.translate("edit_file_widget", u"Add new entry", None))
        self.pswd_label.setText(QCoreApplication.translate("edit_file_widget", u"Password", None))
        self.notes_label.setText(QCoreApplication.translate("edit_file_widget", u"Notes", None))
        self.username_label.setText(QCoreApplication.translate("edit_file_widget", u"Username", None))
        self.title_label.setText(QCoreApplication.translate("edit_file_widget", u"Title", None))
        self.header_base_label.setText(QCoreApplication.translate("edit_file_widget", u"Edit entry for {file_name} file", None))
        self.url_label.setText(QCoreApplication.translate("edit_file_widget", u"URL", None))
    # retranslateUi

