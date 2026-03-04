# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pswd_manager_wigdet.ui'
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
    QHeaderView, QLabel, QLayout, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QSplitter,
    QStackedWidget, QTreeView, QVBoxLayout, QWidget)

class Ui_PswdManagerWidget(object):
    def setupUi(self, PswdManagerWidget):
        if not PswdManagerWidget.objectName():
            PswdManagerWidget.setObjectName(u"PswdManagerWidget")
        PswdManagerWidget.resize(1151, 772)
        self.horizontalLayout = QHBoxLayout(PswdManagerWidget)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.splitter = QSplitter(PswdManagerWidget)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Orientation.Horizontal)
        self.file_tree_widget = QWidget(self.splitter)
        self.file_tree_widget.setObjectName(u"file_tree_widget")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.file_tree_widget.sizePolicy().hasHeightForWidth())
        self.file_tree_widget.setSizePolicy(sizePolicy)
        self.verticalLayout_2 = QVBoxLayout(self.file_tree_widget)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.file_tree_view = QTreeView(self.file_tree_widget)
        self.file_tree_view.setObjectName(u"file_tree_view")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.file_tree_view.sizePolicy().hasHeightForWidth())
        self.file_tree_view.setSizePolicy(sizePolicy1)

        self.verticalLayout_2.addWidget(self.file_tree_view)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setSpacing(8)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)
        self.horizontalLayout_2.setContentsMargins(8, 8, 8, 8)
        self.select_folder_button = QPushButton(self.file_tree_widget)
        self.select_folder_button.setObjectName(u"select_folder_button")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.select_folder_button.sizePolicy().hasHeightForWidth())
        self.select_folder_button.setSizePolicy(sizePolicy2)

        self.horizontalLayout_2.addWidget(self.select_folder_button)

        self.add_file_button = QPushButton(self.file_tree_widget)
        self.add_file_button.setObjectName(u"add_file_button")
        self.add_file_button.setEnabled(False)

        self.horizontalLayout_2.addWidget(self.add_file_button)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.splitter.addWidget(self.file_tree_widget)
        self.stacked_widget = QStackedWidget(self.splitter)
        self.stacked_widget.setObjectName(u"stacked_widget")
        self.master_pswd_page = QWidget()
        self.master_pswd_page.setObjectName(u"master_pswd_page")
        self.verticalLayout_4 = QVBoxLayout(self.master_pswd_page)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.verticalSpacer_2 = QSpacerItem(441, 215, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)

        self.grid_layout = QGridLayout()
        self.grid_layout.setSpacing(10)
        self.grid_layout.setObjectName(u"grid_layout")
        self.login_label = QLabel(self.master_pswd_page)
        self.login_label.setObjectName(u"login_label")
        font = QFont()
        font.setPointSize(9)
        self.login_label.setFont(font)
        self.login_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.grid_layout.addWidget(self.login_label, 0, 2, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(40, 10, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.grid_layout.addItem(self.horizontalSpacer_3, 0, 1, 1, 1)

        self.password_edit = QLineEdit(self.master_pswd_page)
        self.password_edit.setObjectName(u"password_edit")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.password_edit.sizePolicy().hasHeightForWidth())
        self.password_edit.setSizePolicy(sizePolicy3)
        self.password_edit.setMinimumSize(QSize(100, 0))
        self.password_edit.setMaximumSize(QSize(250, 16777215))
        self.password_edit.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.password_edit.setAutoFillBackground(False)
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)

        self.grid_layout.addWidget(self.password_edit, 1, 2, 1, 1)

        self.show_pswd_check_box = QCheckBox(self.master_pswd_page)
        self.show_pswd_check_box.setObjectName(u"show_pswd_check_box")
        self.show_pswd_check_box.setTristate(False)

        self.grid_layout.addWidget(self.show_pswd_check_box, 1, 3, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 1, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.grid_layout.addItem(self.horizontalSpacer, 0, 3, 1, 1)

        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.login_button = QPushButton(self.master_pswd_page)
        self.login_button.setObjectName(u"login_button")
        self.login_button.setEnabled(False)
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.login_button.sizePolicy().hasHeightForWidth())
        self.login_button.setSizePolicy(sizePolicy4)

        self.button_layout.addWidget(self.login_button)


        self.grid_layout.addLayout(self.button_layout, 2, 2, 1, 1)


        self.verticalLayout_4.addLayout(self.grid_layout)

        self.verticalSpacer_3 = QSpacerItem(441, 214, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_3)

        self.stacked_widget.addWidget(self.master_pswd_page)
        self.pswd_details_page = QWidget()
        self.pswd_details_page.setObjectName(u"pswd_details_page")
        self.verticalLayout_5 = QVBoxLayout(self.pswd_details_page)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.header_widget = QWidget(self.pswd_details_page)
        self.header_widget.setObjectName(u"header_widget")
        self.gridLayout_2 = QGridLayout(self.header_widget)
        self.gridLayout_2.setSpacing(0)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(8, 8, 8, 8)
        self.revision_label = QLabel(self.header_widget)
        self.revision_label.setObjectName(u"revision_label")

        self.gridLayout_2.addWidget(self.revision_label, 2, 0, 1, 1)

        self.revision_value_label = QLabel(self.header_widget)
        self.revision_value_label.setObjectName(u"revision_value_label")

        self.gridLayout_2.addWidget(self.revision_value_label, 2, 1, 1, 1)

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

        self.horizontalSpacer_11 = QSpacerItem(80, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_11, 3, 2, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(80, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_2, 3, 0, 1, 1)


        self.verticalLayout_5.addWidget(self.header_widget)

        self.verticalSpacer = QSpacerItem(636, 47, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_5.addItem(self.verticalSpacer)

        self.entry_widget = QWidget(self.pswd_details_page)
        self.entry_widget.setObjectName(u"entry_widget")
        self.gridLayout_3 = QGridLayout(self.entry_widget)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gridLayout_3.setHorizontalSpacing(8)
        self.gridLayout_3.setVerticalSpacing(6)
        self.gridLayout_3.setContentsMargins(8, 8, 8, 8)
        self.username_value_label = QLabel(self.entry_widget)
        self.username_value_label.setObjectName(u"username_value_label")

        self.gridLayout_3.addWidget(self.username_value_label, 2, 2, 1, 2)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer_9, 6, 2, 1, 1)

        self.url_copy_button = QPushButton(self.entry_widget)
        self.url_copy_button.setObjectName(u"url_copy_button")

        self.gridLayout_3.addWidget(self.url_copy_button, 5, 4, 1, 1)

        self.url_value_label = QLabel(self.entry_widget)
        self.url_value_label.setObjectName(u"url_value_label")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.url_value_label.sizePolicy().hasHeightForWidth())
        self.url_value_label.setSizePolicy(sizePolicy5)
        self.url_value_label.setTextFormat(Qt.TextFormat.PlainText)
        self.url_value_label.setScaledContents(False)
        self.url_value_label.setWordWrap(False)
        self.url_value_label.setOpenExternalLinks(False)
        self.url_value_label.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)

        self.gridLayout_3.addWidget(self.url_value_label, 5, 2, 1, 1)

        self.username_copy_utton = QPushButton(self.entry_widget)
        self.username_copy_utton.setObjectName(u"username_copy_utton")
        sizePolicy4.setHeightForWidth(self.username_copy_utton.sizePolicy().hasHeightForWidth())
        self.username_copy_utton.setSizePolicy(sizePolicy4)

        self.gridLayout_3.addWidget(self.username_copy_utton, 2, 4, 1, 1)

        self.horizontalSpacer_10 = QSpacerItem(80, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer_10, 6, 0, 1, 1)

        self.username_label = QLabel(self.entry_widget)
        self.username_label.setObjectName(u"username_label")

        self.gridLayout_3.addWidget(self.username_label, 2, 0, 1, 1)

        self.entry_id_value_label = QLabel(self.entry_widget)
        self.entry_id_value_label.setObjectName(u"entry_id_value_label")

        self.gridLayout_3.addWidget(self.entry_id_value_label, 0, 2, 1, 2)

        self.title_value_label = QLabel(self.entry_widget)
        self.title_value_label.setObjectName(u"title_value_label")

        self.gridLayout_3.addWidget(self.title_value_label, 1, 2, 1, 2)

        self.pswd_label = QLabel(self.entry_widget)
        self.pswd_label.setObjectName(u"pswd_label")

        self.gridLayout_3.addWidget(self.pswd_label, 4, 0, 1, 1)

        self.title_label = QLabel(self.entry_widget)
        self.title_label.setObjectName(u"title_label")

        self.gridLayout_3.addWidget(self.title_label, 1, 0, 1, 1)

        self.entry_id_label = QLabel(self.entry_widget)
        self.entry_id_label.setObjectName(u"entry_id_label")
        self.entry_id_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout_3.addWidget(self.entry_id_label, 0, 0, 1, 1)

        self.url_label = QLabel(self.entry_widget)
        self.url_label.setObjectName(u"url_label")

        self.gridLayout_3.addWidget(self.url_label, 5, 0, 1, 1)

        self.go_to_url_button = QPushButton(self.entry_widget)
        self.go_to_url_button.setObjectName(u"go_to_url_button")

        self.gridLayout_3.addWidget(self.go_to_url_button, 5, 3, 1, 1)

        self.pswd_copy_button = QPushButton(self.entry_widget)
        self.pswd_copy_button.setObjectName(u"pswd_copy_button")
        sizePolicy4.setHeightForWidth(self.pswd_copy_button.sizePolicy().hasHeightForWidth())
        self.pswd_copy_button.setSizePolicy(sizePolicy4)

        self.gridLayout_3.addWidget(self.pswd_copy_button, 4, 4, 1, 1)

        self.pswd_value_edit = QLineEdit(self.entry_widget)
        self.pswd_value_edit.setObjectName(u"pswd_value_edit")
        self.pswd_value_edit.setFrame(False)
        self.pswd_value_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.pswd_value_edit.setReadOnly(True)
        self.pswd_value_edit.setClearButtonEnabled(False)

        self.gridLayout_3.addWidget(self.pswd_value_edit, 4, 2, 1, 2)


        self.verticalLayout_5.addWidget(self.entry_widget)

        self.widget_3 = QWidget(self.pswd_details_page)
        self.widget_3.setObjectName(u"widget_3")
        self.gridLayout = QGridLayout(self.widget_3)
        self.gridLayout.setSpacing(6)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(8, 8, 8, 8)
        self.notes_label = QLabel(self.widget_3)
        self.notes_label.setObjectName(u"notes_label")
        self.notes_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.notes_label, 0, 0, 1, 1)

        self.verticalSpacer_4 = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_4, 1, 0, 1, 1)

        self.horizontalSpacer_7 = QSpacerItem(80, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_7, 2, 0, 1, 1)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_8, 2, 1, 1, 1)

        self.notes_value_label = QLabel(self.widget_3)
        self.notes_value_label.setObjectName(u"notes_value_label")
        self.notes_value_label.setTextFormat(Qt.TextFormat.MarkdownText)
        self.notes_value_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.notes_value_label.setWordWrap(True)

        self.gridLayout.addWidget(self.notes_value_label, 0, 1, 2, 1)


        self.verticalLayout_5.addWidget(self.widget_3)

        self.button_layout_2 = QHBoxLayout()
        self.button_layout_2.setObjectName(u"button_layout_2")
        self.button_layout_2.setContentsMargins(8, 8, 8, 8)
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.button_layout_2.addItem(self.horizontalSpacer_4)

        self.edit_entry_button = QPushButton(self.pswd_details_page)
        self.edit_entry_button.setObjectName(u"edit_entry_button")

        self.button_layout_2.addWidget(self.edit_entry_button)

        self.close_vault_button = QPushButton(self.pswd_details_page)
        self.close_vault_button.setObjectName(u"close_vault_button")

        self.button_layout_2.addWidget(self.close_vault_button)


        self.verticalLayout_5.addLayout(self.button_layout_2)

        self.stacked_widget.addWidget(self.pswd_details_page)
        self.splitter.addWidget(self.stacked_widget)

        self.horizontalLayout.addWidget(self.splitter)


        self.retranslateUi(PswdManagerWidget)

        self.stacked_widget.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(PswdManagerWidget)
    # setupUi

    def retranslateUi(self, PswdManagerWidget):
        PswdManagerWidget.setWindowTitle(QCoreApplication.translate("PswdManagerWidget", u"Form", None))
        self.select_folder_button.setText(QCoreApplication.translate("PswdManagerWidget", u"Select folder", None))
        self.select_folder_button.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"secondary", None))
        self.add_file_button.setText(QCoreApplication.translate("PswdManagerWidget", u"Add new file", None))
        self.add_file_button.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"secondary", None))
        self.login_label.setText(QCoreApplication.translate("PswdManagerWidget", u"Type your master password", None))
        self.show_pswd_check_box.setText(QCoreApplication.translate("PswdManagerWidget", u"show", None))
        self.login_button.setText(QCoreApplication.translate("PswdManagerWidget", u"Login", None))
        self.login_button.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"primary", None))
        self.revision_label.setText(QCoreApplication.translate("PswdManagerWidget", u"Revisions:", None))
        self.revision_label.setProperty(u"variant", "")
        self.revision_value_label.setText(QCoreApplication.translate("PswdManagerWidget", u"n", None))
        self.revision_value_label.setProperty(u"variant", "")
        self.updated_at_value_label.setText(QCoreApplication.translate("PswdManagerWidget", u"dd/mm/rrrr", None))
        self.updated_at_value_label.setProperty(u"variant", "")
        self.updated_at_label.setText(QCoreApplication.translate("PswdManagerWidget", u"Last update:", None))
        self.updated_at_label.setProperty(u"variant", "")
        self.vault_uuid_label.setText(QCoreApplication.translate("PswdManagerWidget", u"uuid", None))
        self.vault_uuid_label.setProperty(u"variant", "")
        self.label.setText(QCoreApplication.translate("PswdManagerWidget", u"mm:ss", None))
        self.label.setProperty(u"variant", "")
        self.username_value_label.setText(QCoreApplication.translate("PswdManagerWidget", u"TextLabel", None))
        self.username_value_label.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"pill", None))
        self.url_copy_button.setText(QCoreApplication.translate("PswdManagerWidget", u"Copy", None))
        self.url_copy_button.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"primary", None))
        self.url_value_label.setText("")
        self.url_value_label.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"pill", None))
        self.username_copy_utton.setText(QCoreApplication.translate("PswdManagerWidget", u"Copy", None))
        self.username_copy_utton.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"primary", None))
        self.username_label.setText(QCoreApplication.translate("PswdManagerWidget", u"Username", None))
        self.username_label.setProperty(u"variant", "")
        self.entry_id_value_label.setText(QCoreApplication.translate("PswdManagerWidget", u"id", None))
        self.entry_id_value_label.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"pill", None))
        self.title_value_label.setText(QCoreApplication.translate("PswdManagerWidget", u"TextLabel", None))
        self.title_value_label.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"pill", None))
        self.pswd_label.setText(QCoreApplication.translate("PswdManagerWidget", u"Password", None))
        self.pswd_label.setProperty(u"variant", "")
        self.title_label.setText(QCoreApplication.translate("PswdManagerWidget", u"Title", None))
        self.title_label.setProperty(u"variant", "")
        self.entry_id_label.setText(QCoreApplication.translate("PswdManagerWidget", u"ID", None))
        self.entry_id_label.setProperty(u"variant", "")
        self.url_label.setText(QCoreApplication.translate("PswdManagerWidget", u"URL", None))
        self.url_label.setProperty(u"variant", "")
        self.go_to_url_button.setText(QCoreApplication.translate("PswdManagerWidget", u"Go to", None))
        self.go_to_url_button.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"primary", None))
        self.pswd_copy_button.setText(QCoreApplication.translate("PswdManagerWidget", u"Copy", None))
        self.pswd_copy_button.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"primary", None))
        self.notes_label.setText(QCoreApplication.translate("PswdManagerWidget", u"Notes", None))
        self.notes_label.setProperty(u"variant", "")
        self.notes_value_label.setText(QCoreApplication.translate("PswdManagerWidget", u"dfsfds", None))
        self.notes_value_label.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"pill", None))
        self.edit_entry_button.setText(QCoreApplication.translate("PswdManagerWidget", u"Edit", None))
        self.edit_entry_button.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"secondary", None))
        self.close_vault_button.setText(QCoreApplication.translate("PswdManagerWidget", u"Close vault", None))
        self.close_vault_button.setProperty(u"variant", QCoreApplication.translate("PswdManagerWidget", u"primary", None))
    # retranslateUi

