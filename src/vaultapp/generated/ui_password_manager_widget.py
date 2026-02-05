# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'password_manager_widget.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QHeaderView,
    QLabel, QPushButton, QSizePolicy, QSpacerItem,
    QSplitter, QTreeView, QVBoxLayout, QWidget)

class Ui_pswd_manager_widget(object):
    def setupUi(self, pswd_manager_widget):
        if not pswd_manager_widget.objectName():
            pswd_manager_widget.setObjectName(u"pswd_manager_widget")
        pswd_manager_widget.resize(800, 600)
        pswd_manager_widget.setMinimumSize(QSize(800, 600))
        self.horizontalLayout = QHBoxLayout(pswd_manager_widget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.splitter = QSplitter(pswd_manager_widget)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Orientation.Horizontal)
        self.file_tree_widget = QWidget(self.splitter)
        self.file_tree_widget.setObjectName(u"file_tree_widget")
        self.verticalLayout = QVBoxLayout(self.file_tree_widget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.file_tree_view = QTreeView(self.file_tree_widget)
        self.file_tree_view.setObjectName(u"file_tree_view")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.file_tree_view.sizePolicy().hasHeightForWidth())
        self.file_tree_view.setSizePolicy(sizePolicy)

        self.verticalLayout.addWidget(self.file_tree_view)

        self.select_folder_button = QPushButton(self.file_tree_widget)
        self.select_folder_button.setObjectName(u"select_folder_button")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.select_folder_button.sizePolicy().hasHeightForWidth())
        self.select_folder_button.setSizePolicy(sizePolicy1)

        self.verticalLayout.addWidget(self.select_folder_button)

        self.splitter.addWidget(self.file_tree_widget)
        self.pswd_details_widget = QWidget(self.splitter)
        self.pswd_details_widget.setObjectName(u"pswd_details_widget")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.pswd_details_widget.sizePolicy().hasHeightForWidth())
        self.pswd_details_widget.setSizePolicy(sizePolicy2)
        self.verticalLayout_3 = QVBoxLayout(self.pswd_details_widget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.header_widget = QWidget(self.pswd_details_widget)
        self.header_widget.setObjectName(u"header_widget")
        self.gridLayout_2 = QGridLayout(self.header_widget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.revision_label = QLabel(self.header_widget)
        self.revision_label.setObjectName(u"revision_label")

        self.gridLayout_2.addWidget(self.revision_label, 2, 0, 1, 1)

        self.revision_value_label = QLabel(self.header_widget)
        self.revision_value_label.setObjectName(u"revision_value_label")

        self.gridLayout_2.addWidget(self.revision_value_label, 2, 1, 1, 1)

        self.horizontalSpacer = QSpacerItem(50, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer, 3, 0, 1, 1)

        self.updated_at_value_label = QLabel(self.header_widget)
        self.updated_at_value_label.setObjectName(u"updated_at_value_label")

        self.gridLayout_2.addWidget(self.updated_at_value_label, 2, 3, 1, 1)

        self.updated_at_label = QLabel(self.header_widget)
        self.updated_at_label.setObjectName(u"updated_at_label")

        self.gridLayout_2.addWidget(self.updated_at_label, 2, 2, 1, 1)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_5, 2, 4, 1, 1)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_6, 3, 1, 1, 1)

        self.vault_uuid_label = QLabel(self.header_widget)
        self.vault_uuid_label.setObjectName(u"vault_uuid_label")

        self.gridLayout_2.addWidget(self.vault_uuid_label, 1, 0, 1, 2)

        self.label = QLabel(self.header_widget)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout_2.addWidget(self.label, 1, 4, 1, 1)


        self.verticalLayout_3.addWidget(self.header_widget)

        self.verticalSpacer = QSpacerItem(20, 50, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_3.addItem(self.verticalSpacer)

        self.entry_widget = QWidget(self.pswd_details_widget)
        self.entry_widget.setObjectName(u"entry_widget")
        self.gridLayout_3 = QGridLayout(self.entry_widget)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.title_label = QLabel(self.entry_widget)
        self.title_label.setObjectName(u"title_label")

        self.gridLayout_3.addWidget(self.title_label, 1, 0, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(50, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer_3, 5, 0, 1, 1)

        self.title_value_label = QLabel(self.entry_widget)
        self.title_value_label.setObjectName(u"title_value_label")

        self.gridLayout_3.addWidget(self.title_value_label, 1, 1, 1, 1)

        self.username_label = QLabel(self.entry_widget)
        self.username_label.setObjectName(u"username_label")

        self.gridLayout_3.addWidget(self.username_label, 2, 0, 1, 1)

        self.url_label = QLabel(self.entry_widget)
        self.url_label.setObjectName(u"url_label")

        self.gridLayout_3.addWidget(self.url_label, 4, 0, 1, 1)

        self.entry_id_label = QLabel(self.entry_widget)
        self.entry_id_label.setObjectName(u"entry_id_label")
        self.entry_id_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout_3.addWidget(self.entry_id_label, 0, 0, 1, 1)

        self.pswd_label = QLabel(self.entry_widget)
        self.pswd_label.setObjectName(u"pswd_label")

        self.gridLayout_3.addWidget(self.pswd_label, 3, 0, 1, 1)

        self.pswd_copy_button = QPushButton(self.entry_widget)
        self.pswd_copy_button.setObjectName(u"pswd_copy_button")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.pswd_copy_button.sizePolicy().hasHeightForWidth())
        self.pswd_copy_button.setSizePolicy(sizePolicy3)

        self.gridLayout_3.addWidget(self.pswd_copy_button, 3, 2, 1, 1)

        self.username_value_label = QLabel(self.entry_widget)
        self.username_value_label.setObjectName(u"username_value_label")

        self.gridLayout_3.addWidget(self.username_value_label, 2, 1, 1, 1)

        self.username_copy_utton = QPushButton(self.entry_widget)
        self.username_copy_utton.setObjectName(u"username_copy_utton")
        sizePolicy3.setHeightForWidth(self.username_copy_utton.sizePolicy().hasHeightForWidth())
        self.username_copy_utton.setSizePolicy(sizePolicy3)

        self.gridLayout_3.addWidget(self.username_copy_utton, 2, 2, 1, 1)

        self.entry_id_value_label = QLabel(self.entry_widget)
        self.entry_id_value_label.setObjectName(u"entry_id_value_label")

        self.gridLayout_3.addWidget(self.entry_id_value_label, 0, 1, 1, 1)

        self.url_value_label = QLabel(self.entry_widget)
        self.url_value_label.setObjectName(u"url_value_label")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.url_value_label.sizePolicy().hasHeightForWidth())
        self.url_value_label.setSizePolicy(sizePolicy4)
        self.url_value_label.setScaledContents(False)
        self.url_value_label.setWordWrap(False)

        self.gridLayout_3.addWidget(self.url_value_label, 4, 1, 1, 1)

        self.pswd_value_label = QLabel(self.entry_widget)
        self.pswd_value_label.setObjectName(u"pswd_value_label")

        self.gridLayout_3.addWidget(self.pswd_value_label, 3, 1, 1, 1)


        self.verticalLayout_3.addWidget(self.entry_widget)

        self.widget_3 = QWidget(self.pswd_details_widget)
        self.widget_3.setObjectName(u"widget_3")
        self.gridLayout = QGridLayout(self.widget_3)
        self.gridLayout.setObjectName(u"gridLayout")
        self.notes_label = QLabel(self.widget_3)
        self.notes_label.setObjectName(u"notes_label")
        self.notes_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.notes_label, 0, 0, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_2, 1, 0, 1, 1)

        self.notes_value_label = QLabel(self.widget_3)
        self.notes_value_label.setObjectName(u"notes_value_label")
        self.notes_value_label.setTextFormat(Qt.TextFormat.MarkdownText)
        self.notes_value_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.notes_value_label.setWordWrap(True)

        self.gridLayout.addWidget(self.notes_value_label, 0, 1, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(50, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 2, 0, 1, 1)


        self.verticalLayout_3.addWidget(self.widget_3)

        self.edit_entry_button = QPushButton(self.pswd_details_widget)
        self.edit_entry_button.setObjectName(u"edit_entry_button")

        self.verticalLayout_3.addWidget(self.edit_entry_button)

        self.splitter.addWidget(self.pswd_details_widget)

        self.horizontalLayout.addWidget(self.splitter)


        self.retranslateUi(pswd_manager_widget)

        QMetaObject.connectSlotsByName(pswd_manager_widget)
    # setupUi

    def retranslateUi(self, pswd_manager_widget):
        pswd_manager_widget.setWindowTitle(QCoreApplication.translate("pswd_manager_widget", u"Form", None))
        self.select_folder_button.setText(QCoreApplication.translate("pswd_manager_widget", u"PushButton", None))
        self.revision_label.setText(QCoreApplication.translate("pswd_manager_widget", u"Revisions:", None))
        self.revision_value_label.setText(QCoreApplication.translate("pswd_manager_widget", u"n", None))
        self.updated_at_value_label.setText(QCoreApplication.translate("pswd_manager_widget", u"dd/mm/rrrr", None))
        self.updated_at_label.setText(QCoreApplication.translate("pswd_manager_widget", u"Last update:", None))
        self.vault_uuid_label.setText(QCoreApplication.translate("pswd_manager_widget", u"uuid", None))
        self.label.setText(QCoreApplication.translate("pswd_manager_widget", u"mm:ss", None))
        self.title_label.setText(QCoreApplication.translate("pswd_manager_widget", u"Title", None))
        self.title_value_label.setText(QCoreApplication.translate("pswd_manager_widget", u"TextLabel", None))
        self.username_label.setText(QCoreApplication.translate("pswd_manager_widget", u"Username", None))
        self.url_label.setText(QCoreApplication.translate("pswd_manager_widget", u"URL", None))
        self.entry_id_label.setText(QCoreApplication.translate("pswd_manager_widget", u"ID", None))
        self.pswd_label.setText(QCoreApplication.translate("pswd_manager_widget", u"Password", None))
        self.pswd_copy_button.setText(QCoreApplication.translate("pswd_manager_widget", u"Copy", None))
        self.username_value_label.setText(QCoreApplication.translate("pswd_manager_widget", u"TextLabel", None))
        self.username_copy_utton.setText(QCoreApplication.translate("pswd_manager_widget", u"Copy", None))
        self.entry_id_value_label.setText(QCoreApplication.translate("pswd_manager_widget", u"id", None))
        self.url_value_label.setText(QCoreApplication.translate("pswd_manager_widget", u"https://github.com/copilot/c/726f6894-bd05-4a2c-ab30-2a3b397316e2", None))
        self.pswd_value_label.setText(QCoreApplication.translate("pswd_manager_widget", u"TextLabel", None))
        self.notes_label.setText(QCoreApplication.translate("pswd_manager_widget", u"Notes", None))
        self.notes_value_label.setText(QCoreApplication.translate("pswd_manager_widget", u"tu jest jaki\u015b przyk\u0142adowy opis chuj wie czego elo", None))
        self.edit_entry_button.setText(QCoreApplication.translate("pswd_manager_widget", u"Edit", None))
    # retranslateUi

