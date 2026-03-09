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
    QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(535, 530)
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setObjectName(u"gridLayout")
        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.button_layout.addItem(self.horizontalSpacer)

        self.generate_button = QPushButton(Form)
        self.generate_button.setObjectName(u"generate_button")

        self.button_layout.addWidget(self.generate_button)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.button_layout.addItem(self.horizontalSpacer_2)


        self.gridLayout.addLayout(self.button_layout, 10, 0, 1, 2)

        self.verticalSpacer_3 = QSpacerItem(253, 117, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_3, 9, 0, 1, 1)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.pswd_edit = QLineEdit(Form)
        self.pswd_edit.setObjectName(u"pswd_edit")

        self.horizontalLayout_3.addWidget(self.pswd_edit)

        self.copy_button = QPushButton(Form)
        self.copy_button.setObjectName(u"copy_button")

        self.horizontalLayout_3.addWidget(self.copy_button)


        self.gridLayout.addLayout(self.horizontalLayout_3, 3, 0, 1, 2)

        self.pswd_lenght_label = QLabel(Form)
        self.pswd_lenght_label.setObjectName(u"pswd_lenght_label")

        self.gridLayout.addWidget(self.pswd_lenght_label, 5, 0, 1, 1)

        self.seed_grupBox = QGroupBox(Form)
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


        self.gridLayout.addWidget(self.seed_grupBox, 8, 1, 1, 1)

        self.verticalSpacer_4 = QSpacerItem(252, 37, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout.addItem(self.verticalSpacer_4, 7, 1, 1, 1)

        self.pswd_lenght_slider = QSlider(Form)
        self.pswd_lenght_slider.setObjectName(u"pswd_lenght_slider")
        self.pswd_lenght_slider.setMinimum(8)
        self.pswd_lenght_slider.setMaximum(24)
        self.pswd_lenght_slider.setSliderPosition(12)
        self.pswd_lenght_slider.setOrientation(Qt.Orientation.Horizontal)

        self.gridLayout.addWidget(self.pswd_lenght_slider, 6, 0, 1, 2)

        self.pswd_label = QLabel(Form)
        self.pswd_label.setObjectName(u"pswd_label")

        self.gridLayout.addWidget(self.pswd_label, 2, 0, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_5)

        self.pswd_lenght_edit = QLineEdit(Form)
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


        self.gridLayout.addLayout(self.horizontalLayout_2, 5, 1, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(253, 37, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout.addItem(self.verticalSpacer_2, 1, 0, 1, 1)

        self.header_label = QLabel(Form)
        self.header_label.setObjectName(u"header_label")
        self.header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.header_label, 0, 0, 1, 2)

        self.horizontalSpacer_3 = QSpacerItem(253, 37, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_3, 7, 0, 1, 1)

        self.chars_groupBox = QGroupBox(Form)
        self.chars_groupBox.setObjectName(u"chars_groupBox")
        self.gridLayout_2 = QGridLayout(self.chars_groupBox)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.uppercase_checkBox = QCheckBox(self.chars_groupBox)
        self.uppercase_checkBox.setObjectName(u"uppercase_checkBox")
        self.uppercase_checkBox.setChecked(True)

        self.gridLayout_2.addWidget(self.uppercase_checkBox, 0, 0, 1, 1)

        self.lowercase_checkBox = QCheckBox(self.chars_groupBox)
        self.lowercase_checkBox.setObjectName(u"lowercase_checkBox")
        self.lowercase_checkBox.setChecked(True)

        self.gridLayout_2.addWidget(self.lowercase_checkBox, 0, 1, 1, 1)

        self.numbers_checkBox = QCheckBox(self.chars_groupBox)
        self.numbers_checkBox.setObjectName(u"numbers_checkBox")
        self.numbers_checkBox.setChecked(True)

        self.gridLayout_2.addWidget(self.numbers_checkBox, 1, 0, 1, 1)

        self.symbols_checkBox = QCheckBox(self.chars_groupBox)
        self.symbols_checkBox.setObjectName(u"symbols_checkBox")
        self.symbols_checkBox.setChecked(True)

        self.gridLayout_2.addWidget(self.symbols_checkBox, 1, 1, 1, 1)


        self.gridLayout.addWidget(self.chars_groupBox, 8, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.gridLayout.addItem(self.verticalSpacer, 4, 0, 1, 1)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.generate_button.setText(QCoreApplication.translate("Form", u"Generate", None))
        self.generate_button.setProperty(u"variant", QCoreApplication.translate("Form", u"primary", None))
        self.copy_button.setText(QCoreApplication.translate("Form", u"Copy", None))
        self.copy_button.setProperty(u"variant", QCoreApplication.translate("Form", u"primary", None))
        self.pswd_lenght_label.setText(QCoreApplication.translate("Form", u"Password lenght", None))
        self.seed_grupBox.setTitle(QCoreApplication.translate("Form", u"Salt type", None))
        self.system_radioButton.setText(QCoreApplication.translate("Form", u"by system", None))
        self.mouse_radioButton.setText(QCoreApplication.translate("Form", u"by mouse movement", None))
        self.pswd_label.setText(QCoreApplication.translate("Form", u"Your password", None))
        self.header_label.setText(QCoreApplication.translate("Form", u"Password generator", None))
        self.chars_groupBox.setTitle(QCoreApplication.translate("Form", u"Characters types", None))
        self.uppercase_checkBox.setText(QCoreApplication.translate("Form", u"Upper case", None))
        self.lowercase_checkBox.setText(QCoreApplication.translate("Form", u"Lower case", None))
        self.numbers_checkBox.setText(QCoreApplication.translate("Form", u"Numbers", None))
        self.symbols_checkBox.setText(QCoreApplication.translate("Form", u"Symbols", None))
    # retranslateUi

