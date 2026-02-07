# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pswd_details_widget.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_PswdDetailsWidget(object):
    def setupUi(self, PswdDetailsWidget):
        if not PswdDetailsWidget.objectName():
            PswdDetailsWidget.setObjectName(u"PswdDetailsWidget")
        PswdDetailsWidget.resize(693, 625)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(PswdDetailsWidget.sizePolicy().hasHeightForWidth())
        PswdDetailsWidget.setSizePolicy(sizePolicy)
        PswdDetailsWidget.setMinimumSize(QSize(0, 0))
        self.horizontalLayout = QHBoxLayout(PswdDetailsWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pswd_details_widget = QWidget(PswdDetailsWidget)
        self.pswd_details_widget.setObjectName(u"pswd_details_widget")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.pswd_details_widget.sizePolicy().hasHeightForWidth())
        self.pswd_details_widget.setSizePolicy(sizePolicy1)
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
        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer_7, 5, 2, 1, 1)

        self.url_label = QLabel(self.entry_widget)
        self.url_label.setObjectName(u"url_label")

        self.gridLayout_3.addWidget(self.url_label, 4, 0, 1, 1)

        self.url_value_label = QLabel(self.entry_widget)
        self.url_value_label.setObjectName(u"url_value_label")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.url_value_label.sizePolicy().hasHeightForWidth())
        self.url_value_label.setSizePolicy(sizePolicy2)
        self.url_value_label.setTextFormat(Qt.TextFormat.RichText)
        self.url_value_label.setScaledContents(False)
        self.url_value_label.setWordWrap(False)
        self.url_value_label.setOpenExternalLinks(True)
        self.url_value_label.setTextInteractionFlags(Qt.TextInteractionFlag.LinksAccessibleByKeyboard|Qt.TextInteractionFlag.LinksAccessibleByMouse|Qt.TextInteractionFlag.TextBrowserInteraction|Qt.TextInteractionFlag.TextSelectableByKeyboard|Qt.TextInteractionFlag.TextSelectableByMouse)

        self.gridLayout_3.addWidget(self.url_value_label, 4, 2, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(50, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_3.addItem(self.horizontalSpacer_3, 5, 0, 1, 1)

        self.pswd_copy_button = QPushButton(self.entry_widget)
        self.pswd_copy_button.setObjectName(u"pswd_copy_button")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.pswd_copy_button.sizePolicy().hasHeightForWidth())
        self.pswd_copy_button.setSizePolicy(sizePolicy3)

        self.gridLayout_3.addWidget(self.pswd_copy_button, 3, 4, 1, 1)

        self.entry_id_label = QLabel(self.entry_widget)
        self.entry_id_label.setObjectName(u"entry_id_label")
        self.entry_id_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout_3.addWidget(self.entry_id_label, 0, 0, 1, 1)

        self.title_label = QLabel(self.entry_widget)
        self.title_label.setObjectName(u"title_label")

        self.gridLayout_3.addWidget(self.title_label, 1, 0, 1, 1)

        self.pswd_label = QLabel(self.entry_widget)
        self.pswd_label.setObjectName(u"pswd_label")

        self.gridLayout_3.addWidget(self.pswd_label, 3, 0, 1, 1)

        self.url_copy_button = QPushButton(self.entry_widget)
        self.url_copy_button.setObjectName(u"url_copy_button")

        self.gridLayout_3.addWidget(self.url_copy_button, 4, 4, 1, 1)

        self.username_copy_utton = QPushButton(self.entry_widget)
        self.username_copy_utton.setObjectName(u"username_copy_utton")
        sizePolicy3.setHeightForWidth(self.username_copy_utton.sizePolicy().hasHeightForWidth())
        self.username_copy_utton.setSizePolicy(sizePolicy3)

        self.gridLayout_3.addWidget(self.username_copy_utton, 2, 4, 1, 1)

        self.username_label = QLabel(self.entry_widget)
        self.username_label.setObjectName(u"username_label")

        self.gridLayout_3.addWidget(self.username_label, 2, 0, 1, 1)

        self.go_to_url_button = QPushButton(self.entry_widget)
        self.go_to_url_button.setObjectName(u"go_to_url_button")

        self.gridLayout_3.addWidget(self.go_to_url_button, 4, 3, 1, 1)

        self.pswd_value_edit = QLineEdit(self.entry_widget)
        self.pswd_value_edit.setObjectName(u"pswd_value_edit")
        self.pswd_value_edit.setFrame(False)
        self.pswd_value_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.pswd_value_edit.setReadOnly(True)
        self.pswd_value_edit.setClearButtonEnabled(False)

        self.gridLayout_3.addWidget(self.pswd_value_edit, 3, 2, 1, 2)

        self.username_value_label = QLabel(self.entry_widget)
        self.username_value_label.setObjectName(u"username_value_label")

        self.gridLayout_3.addWidget(self.username_value_label, 2, 2, 1, 2)

        self.title_value_label = QLabel(self.entry_widget)
        self.title_value_label.setObjectName(u"title_value_label")

        self.gridLayout_3.addWidget(self.title_value_label, 1, 2, 1, 2)

        self.entry_id_value_label = QLabel(self.entry_widget)
        self.entry_id_value_label.setObjectName(u"entry_id_value_label")

        self.gridLayout_3.addWidget(self.entry_id_value_label, 0, 2, 1, 2)


        self.verticalLayout_3.addWidget(self.entry_widget)

        self.widget_3 = QWidget(self.pswd_details_widget)
        self.widget_3.setObjectName(u"widget_3")
        self.gridLayout = QGridLayout(self.widget_3)
        self.gridLayout.setObjectName(u"gridLayout")
        self.notes_label = QLabel(self.widget_3)
        self.notes_label.setObjectName(u"notes_label")
        self.notes_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.notes_label, 0, 0, 1, 1)

        self.notes_value_label = QLabel(self.widget_3)
        self.notes_value_label.setObjectName(u"notes_value_label")
        self.notes_value_label.setTextFormat(Qt.TextFormat.MarkdownText)
        self.notes_value_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.notes_value_label.setWordWrap(True)

        self.gridLayout.addWidget(self.notes_value_label, 0, 1, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_2, 1, 0, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(50, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 2, 0, 1, 1)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_8, 1, 1, 1, 1)


        self.verticalLayout_3.addWidget(self.widget_3)

        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.button_layout.setContentsMargins(0, -1, 9, -1)
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.button_layout.addItem(self.horizontalSpacer_4)

        self.edit_entry_button = QPushButton(self.pswd_details_widget)
        self.edit_entry_button.setObjectName(u"edit_entry_button")

        self.button_layout.addWidget(self.edit_entry_button)

        self.close_vault_button = QPushButton(self.pswd_details_widget)
        self.close_vault_button.setObjectName(u"close_vault_button")

        self.button_layout.addWidget(self.close_vault_button)


        self.verticalLayout_3.addLayout(self.button_layout)


        self.horizontalLayout.addWidget(self.pswd_details_widget)

        QWidget.setTabOrder(self.username_copy_utton, self.pswd_copy_button)
        QWidget.setTabOrder(self.pswd_copy_button, self.edit_entry_button)
        QWidget.setTabOrder(self.edit_entry_button, self.close_vault_button)

        self.retranslateUi(PswdDetailsWidget)

        QMetaObject.connectSlotsByName(PswdDetailsWidget)
    # setupUi

    def retranslateUi(self, PswdDetailsWidget):
        PswdDetailsWidget.setWindowTitle(QCoreApplication.translate("PswdDetailsWidget", u"Form", None))
        self.revision_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"Revisions:", None))
        self.revision_value_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"n", None))
        self.updated_at_value_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"dd/mm/rrrr", None))
        self.updated_at_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"Last update:", None))
        self.vault_uuid_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"uuid", None))
        self.label.setText(QCoreApplication.translate("PswdDetailsWidget", u"mm:ss", None))
        self.url_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"URL", None))
        self.url_value_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"https://github.com/copilot/c/726f6894-bd05-4a2c-ab30-2a3b397316e2", None))
        self.pswd_copy_button.setText(QCoreApplication.translate("PswdDetailsWidget", u"Copy", None))
        self.entry_id_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"ID", None))
        self.title_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"Title", None))
        self.pswd_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"Password", None))
        self.url_copy_button.setText(QCoreApplication.translate("PswdDetailsWidget", u"PushButton", None))
        self.username_copy_utton.setText(QCoreApplication.translate("PswdDetailsWidget", u"Copy", None))
        self.username_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"Username", None))
        self.go_to_url_button.setText(QCoreApplication.translate("PswdDetailsWidget", u"PushButton", None))
        self.username_value_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"TextLabel", None))
        self.title_value_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"TextLabel", None))
        self.entry_id_value_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"id", None))
        self.notes_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"Notes", None))
        self.notes_value_label.setText(QCoreApplication.translate("PswdDetailsWidget", u"tu jest jaki\u015b przyk\u0142adowy opis chuj wie czego elo", None))
        self.edit_entry_button.setText(QCoreApplication.translate("PswdDetailsWidget", u"Edit", None))
        self.close_vault_button.setText(QCoreApplication.translate("PswdDetailsWidget", u"Close vault", None))
    # retranslateUi

