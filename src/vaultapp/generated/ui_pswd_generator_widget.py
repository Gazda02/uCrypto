# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pswd_generator_widget.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QRadioButton, QSizePolicy, QSlider, QSpacerItem,
    QStackedWidget, QVBoxLayout, QWidget)

class Ui_PswdGeneratortWidget(object):
    def setupUi(self, PswdGeneratortWidget):
        if not PswdGeneratortWidget.objectName():
            PswdGeneratortWidget.setObjectName(u"PswdGeneratortWidget")
        PswdGeneratortWidget.resize(547, 530)
        self.verticalLayout = QVBoxLayout(PswdGeneratortWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.stackedWidget = QStackedWidget(PswdGeneratortWidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.password_generator_page = QWidget()
        self.password_generator_page.setObjectName(u"password_generator_page")
        self.gridLayout_2 = QGridLayout(self.password_generator_page)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.button_layout.addItem(self.horizontalSpacer)

        self.generate_button = QPushButton(self.password_generator_page)
        self.generate_button.setObjectName(u"generate_button")

        self.button_layout.addWidget(self.generate_button)


        self.gridLayout_2.addLayout(self.button_layout, 10, 0, 1, 2)

        self.chars_groupBox = QGroupBox(self.password_generator_page)
        self.chars_groupBox.setObjectName(u"chars_groupBox")
        self.gridLayout_3 = QGridLayout(self.chars_groupBox)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.uppercase_checkBox = QCheckBox(self.chars_groupBox)
        self.uppercase_checkBox.setObjectName(u"uppercase_checkBox")
        self.uppercase_checkBox.setChecked(True)

        self.gridLayout_3.addWidget(self.uppercase_checkBox, 0, 0, 1, 1)

        self.lowercase_checkBox = QCheckBox(self.chars_groupBox)
        self.lowercase_checkBox.setObjectName(u"lowercase_checkBox")
        self.lowercase_checkBox.setChecked(True)

        self.gridLayout_3.addWidget(self.lowercase_checkBox, 0, 1, 1, 1)

        self.numbers_checkBox = QCheckBox(self.chars_groupBox)
        self.numbers_checkBox.setObjectName(u"numbers_checkBox")
        self.numbers_checkBox.setChecked(True)

        self.gridLayout_3.addWidget(self.numbers_checkBox, 1, 0, 1, 1)

        self.symbols_checkBox = QCheckBox(self.chars_groupBox)
        self.symbols_checkBox.setObjectName(u"symbols_checkBox")
        self.symbols_checkBox.setChecked(True)

        self.gridLayout_3.addWidget(self.symbols_checkBox, 1, 1, 1, 1)


        self.gridLayout_2.addWidget(self.chars_groupBox, 8, 0, 1, 1)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.pswd_edit = QLineEdit(self.password_generator_page)
        self.pswd_edit.setObjectName(u"pswd_edit")

        self.horizontalLayout_3.addWidget(self.pswd_edit)

        self.action_button = QPushButton(self.password_generator_page)
        self.action_button.setObjectName(u"action_button")

        self.horizontalLayout_3.addWidget(self.action_button)


        self.gridLayout_2.addLayout(self.horizontalLayout_3, 2, 0, 1, 2)

        self.verticalSpacer_2 = QSpacerItem(253, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout_2.addItem(self.verticalSpacer_2, 0, 0, 1, 1)

        self.verticalSpacer_3 = QSpacerItem(253, 117, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer_3, 9, 0, 1, 1)

        self.pswd_label = QLabel(self.password_generator_page)
        self.pswd_label.setObjectName(u"pswd_label")

        self.gridLayout_2.addWidget(self.pswd_label, 1, 0, 1, 2)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout_2.addItem(self.verticalSpacer, 3, 0, 1, 1)

        self.pswd_lenght_label = QLabel(self.password_generator_page)
        self.pswd_lenght_label.setObjectName(u"pswd_lenght_label")

        self.gridLayout_2.addWidget(self.pswd_lenght_label, 4, 0, 1, 1)

        self.seed_grupBox = QGroupBox(self.password_generator_page)
        self.seed_grupBox.setObjectName(u"seed_grupBox")
        self.verticalLayout_2 = QVBoxLayout(self.seed_grupBox)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.system_radioButton = QRadioButton(self.seed_grupBox)
        self.system_radioButton.setObjectName(u"system_radioButton")
        self.system_radioButton.setChecked(True)

        self.verticalLayout_2.addWidget(self.system_radioButton)

        self.mouse_radioButton = QRadioButton(self.seed_grupBox)
        self.mouse_radioButton.setObjectName(u"mouse_radioButton")

        self.verticalLayout_2.addWidget(self.mouse_radioButton)


        self.gridLayout_2.addWidget(self.seed_grupBox, 8, 1, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pswd_lenght_slider = QSlider(self.password_generator_page)
        self.pswd_lenght_slider.setObjectName(u"pswd_lenght_slider")
        self.pswd_lenght_slider.setMinimum(8)
        self.pswd_lenght_slider.setMaximum(32)
        self.pswd_lenght_slider.setSliderPosition(12)
        self.pswd_lenght_slider.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_2.addWidget(self.pswd_lenght_slider)

        self.pswd_lenght_edit = QLineEdit(self.password_generator_page)
        self.pswd_lenght_edit.setObjectName(u"pswd_lenght_edit")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pswd_lenght_edit.sizePolicy().hasHeightForWidth())
        self.pswd_lenght_edit.setSizePolicy(sizePolicy)
        self.pswd_lenght_edit.setMaximumSize(QSize(50, 16777215))
        self.pswd_lenght_edit.setBaseSize(QSize(0, 0))
        self.pswd_lenght_edit.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.pswd_lenght_edit.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_2.addWidget(self.pswd_lenght_edit)


        self.gridLayout_2.addLayout(self.horizontalLayout_2, 5, 0, 1, 2)

        self.verticalSpacer_4 = QSpacerItem(252, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout_2.addItem(self.verticalSpacer_4, 6, 1, 1, 1)

        self.stackedWidget.addWidget(self.password_generator_page)

        self.verticalLayout.addWidget(self.stackedWidget)


        self.retranslateUi(PswdGeneratortWidget)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(PswdGeneratortWidget)
    # setupUi

    def retranslateUi(self, PswdGeneratortWidget):
        PswdGeneratortWidget.setWindowTitle(QCoreApplication.translate("PswdGeneratortWidget", u"Form", None))
        self.generate_button.setText(QCoreApplication.translate("PswdGeneratortWidget", u"Generate", None))
        self.generate_button.setProperty(u"variant", QCoreApplication.translate("PswdGeneratortWidget", u"primary", None))
        self.chars_groupBox.setTitle(QCoreApplication.translate("PswdGeneratortWidget", u"Characters types", None))
        self.uppercase_checkBox.setText(QCoreApplication.translate("PswdGeneratortWidget", u"Upper case", None))
        self.lowercase_checkBox.setText(QCoreApplication.translate("PswdGeneratortWidget", u"Lower case", None))
        self.numbers_checkBox.setText(QCoreApplication.translate("PswdGeneratortWidget", u"Numbers", None))
        self.symbols_checkBox.setText(QCoreApplication.translate("PswdGeneratortWidget", u"Symbols", None))
        self.action_button.setText(QCoreApplication.translate("PswdGeneratortWidget", u"Action", None))
        self.action_button.setProperty(u"variant", QCoreApplication.translate("PswdGeneratortWidget", u"primary", None))
        self.pswd_label.setText(QCoreApplication.translate("PswdGeneratortWidget", u"Your password", None))
        self.pswd_lenght_label.setText(QCoreApplication.translate("PswdGeneratortWidget", u"Password lenght", None))
        self.seed_grupBox.setTitle(QCoreApplication.translate("PswdGeneratortWidget", u"Salt type", None))
        self.system_radioButton.setText(QCoreApplication.translate("PswdGeneratortWidget", u"by system", None))
        self.mouse_radioButton.setText(QCoreApplication.translate("PswdGeneratortWidget", u"by mouse movement", None))
    # retranslateUi

