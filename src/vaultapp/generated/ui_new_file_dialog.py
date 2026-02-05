# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'new_file_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QProgressBar,
    QPushButton, QRadioButton, QSizePolicy, QSlider,
    QSpacerItem, QStackedWidget, QVBoxLayout, QWidget)

class Ui_new_file_dialog(object):
    def setupUi(self, new_file_dialog):
        if not new_file_dialog.objectName():
            new_file_dialog.setObjectName(u"new_file_dialog")
        new_file_dialog.resize(600, 400)
        new_file_dialog.setBaseSize(QSize(600, 400))
        self.gridLayout_3 = QGridLayout(new_file_dialog)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.prev_button = QPushButton(new_file_dialog)
        self.prev_button.setObjectName(u"prev_button")
        self.prev_button.setEnabled(True)

        self.button_layout.addWidget(self.prev_button)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.button_layout.addItem(self.horizontalSpacer)

        self.next_button = QPushButton(new_file_dialog)
        self.next_button.setObjectName(u"next_button")

        self.button_layout.addWidget(self.next_button)


        self.gridLayout_3.addLayout(self.button_layout, 1, 0, 1, 1)

        self.stackedWidget = QStackedWidget(new_file_dialog)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.master_pswd_page = QWidget()
        self.master_pswd_page.setObjectName(u"master_pswd_page")
        self.verticalLayout_6 = QVBoxLayout(self.master_pswd_page)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.header_master_lable = QLabel(self.master_pswd_page)
        self.header_master_lable.setObjectName(u"header_master_lable")
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(12)
        self.header_master_lable.setFont(font)
        self.header_master_lable.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_6.addWidget(self.header_master_lable)

        self.verticalSpacer_11 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_6.addItem(self.verticalSpacer_11)

        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_4, 0, 0, 1, 1)

        self.master_pswd_edit = QLineEdit(self.master_pswd_page)
        self.master_pswd_edit.setObjectName(u"master_pswd_edit")

        self.gridLayout_2.addWidget(self.master_pswd_edit, 3, 1, 1, 1)

        self.master_pswd_lable = QLabel(self.master_pswd_page)
        self.master_pswd_lable.setObjectName(u"master_pswd_lable")

        self.gridLayout_2.addWidget(self.master_pswd_lable, 2, 1, 1, 1)

        self.file_name_label = QLabel(self.master_pswd_page)
        self.file_name_label.setObjectName(u"file_name_label")

        self.gridLayout_2.addWidget(self.file_name_label, 0, 1, 1, 1)

        self.file_name_edit = QLineEdit(self.master_pswd_page)
        self.file_name_edit.setObjectName(u"file_name_edit")

        self.gridLayout_2.addWidget(self.file_name_edit, 1, 1, 1, 1)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_6, 0, 2, 1, 1)


        self.verticalLayout_6.addLayout(self.gridLayout_2)

        self.verticalSpacer_10 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_6.addItem(self.verticalSpacer_10)

        self.stackedWidget.addWidget(self.master_pswd_page)
        self.base_data_page = QWidget()
        self.base_data_page.setObjectName(u"base_data_page")
        self.gridLayout = QGridLayout(self.base_data_page)
        self.gridLayout.setObjectName(u"gridLayout")
        self.error_lable = QLabel(self.base_data_page)
        self.error_lable.setObjectName(u"error_lable")

        self.gridLayout.addWidget(self.error_lable, 5, 0, 1, 1)

        self.stackedWidget.addWidget(self.base_data_page)
        self.parameters_page = QWidget()
        self.parameters_page.setObjectName(u"parameters_page")
        self.verticalLayout_8 = QVBoxLayout(self.parameters_page)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalSpacer_12 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_8.addItem(self.verticalSpacer_12)

        self.select_parameters = QGroupBox(self.parameters_page)
        self.select_parameters.setObjectName(u"select_parameters")
        self.verticalLayout_7 = QVBoxLayout(self.select_parameters)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.low_radioButton = QRadioButton(self.select_parameters)
        self.low_radioButton.setObjectName(u"low_radioButton")

        self.verticalLayout_7.addWidget(self.low_radioButton)

        self.medium_radioButton = QRadioButton(self.select_parameters)
        self.medium_radioButton.setObjectName(u"medium_radioButton")

        self.verticalLayout_7.addWidget(self.medium_radioButton)

        self.high_radioButton = QRadioButton(self.select_parameters)
        self.high_radioButton.setObjectName(u"high_radioButton")

        self.verticalLayout_7.addWidget(self.high_radioButton)

        self.ultra_radioButton = QRadioButton(self.select_parameters)
        self.ultra_radioButton.setObjectName(u"ultra_radioButton")

        self.verticalLayout_7.addWidget(self.ultra_radioButton)

        self.custom_radioButton = QRadioButton(self.select_parameters)
        self.custom_radioButton.setObjectName(u"custom_radioButton")

        self.verticalLayout_7.addWidget(self.custom_radioButton)


        self.verticalLayout_8.addWidget(self.select_parameters)

        self.verticalSpacer_13 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_8.addItem(self.verticalSpacer_13)

        self.warning_lable = QLabel(self.parameters_page)
        self.warning_lable.setObjectName(u"warning_lable")

        self.verticalLayout_8.addWidget(self.warning_lable)

        self.stackedWidget.addWidget(self.parameters_page)
        self.custom_parameters_page = QWidget()
        self.custom_parameters_page.setObjectName(u"custom_parameters_page")
        self.gridLayout_4 = QGridLayout(self.custom_parameters_page)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.horizontalSlider_3 = QSlider(self.custom_parameters_page)
        self.horizontalSlider_3.setObjectName(u"horizontalSlider_3")
        self.horizontalSlider_3.setMinimum(1)
        self.horizontalSlider_3.setMaximum(10)
        self.horizontalSlider_3.setOrientation(Qt.Orientation.Horizontal)

        self.gridLayout_4.addWidget(self.horizontalSlider_3, 9, 1, 1, 1)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer_8, 0, 0, 1, 1)

        self.lineEdit_2 = QLineEdit(self.custom_parameters_page)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setMaximumSize(QSize(35, 16777215))

        self.gridLayout_4.addWidget(self.lineEdit_2, 6, 2, 1, 1)

        self.lineEdit_3 = QLineEdit(self.custom_parameters_page)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setMaximumSize(QSize(35, 16777215))

        self.gridLayout_4.addWidget(self.lineEdit_3, 9, 2, 1, 1)

        self.verticalSpacer_16 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout_4.addItem(self.verticalSpacer_16, 4, 1, 1, 1)

        self.verticalSpacer_14 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_4.addItem(self.verticalSpacer_14, 10, 1, 1, 1)

        self.lineEdit = QLineEdit(self.custom_parameters_page)
        self.lineEdit.setObjectName(u"lineEdit")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(10)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.lineEdit.sizePolicy().hasHeightForWidth())
        self.lineEdit.setSizePolicy(sizePolicy)
        self.lineEdit.setMaximumSize(QSize(35, 16777215))

        self.gridLayout_4.addWidget(self.lineEdit, 3, 2, 1, 1)

        self.horizontalSlider_2 = QSlider(self.custom_parameters_page)
        self.horizontalSlider_2.setObjectName(u"horizontalSlider_2")
        self.horizontalSlider_2.setMinimum(8)
        self.horizontalSlider_2.setMaximum(2048)
        self.horizontalSlider_2.setOrientation(Qt.Orientation.Horizontal)

        self.gridLayout_4.addWidget(self.horizontalSlider_2, 6, 1, 1, 1)

        self.verticalSpacer_15 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout_4.addItem(self.verticalSpacer_15, 7, 1, 1, 1)

        self.header_parameters_label = QLabel(self.custom_parameters_page)
        self.header_parameters_label.setObjectName(u"header_parameters_label")
        self.header_parameters_label.setFont(font)
        self.header_parameters_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_4.addWidget(self.header_parameters_label, 0, 1, 1, 1)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer_7, 0, 3, 1, 1)

        self.horizontalSlider = QSlider(self.custom_parameters_page)
        self.horizontalSlider.setObjectName(u"horizontalSlider")
        self.horizontalSlider.setMinimum(1)
        self.horizontalSlider.setMaximum(10)
        self.horizontalSlider.setOrientation(Qt.Orientation.Horizontal)

        self.gridLayout_4.addWidget(self.horizontalSlider, 3, 1, 1, 1)

        self.label_6 = QLabel(self.custom_parameters_page)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout_4.addWidget(self.label_6, 8, 1, 1, 1)

        self.label = QLabel(self.custom_parameters_page)
        self.label.setObjectName(u"label")

        self.gridLayout_4.addWidget(self.label, 2, 1, 1, 1)

        self.label_5 = QLabel(self.custom_parameters_page)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout_4.addWidget(self.label_5, 5, 1, 1, 1)

        self.verticalSpacer_17 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout_4.addItem(self.verticalSpacer_17, 1, 1, 1, 1)

        self.stackedWidget.addWidget(self.custom_parameters_page)
        self.salt_generation_page = QWidget()
        self.salt_generation_page.setObjectName(u"salt_generation_page")
        self.verticalLayout_2 = QVBoxLayout(self.salt_generation_page)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_3)

        self.salt_box = QGroupBox(self.salt_generation_page)
        self.salt_box.setObjectName(u"salt_box")
        self.verticalLayout_4 = QVBoxLayout(self.salt_box)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.by_system_radioButton = QRadioButton(self.salt_box)
        self.by_system_radioButton.setObjectName(u"by_system_radioButton")

        self.verticalLayout_4.addWidget(self.by_system_radioButton)

        self.by_mouse_radioButton = QRadioButton(self.salt_box)
        self.by_mouse_radioButton.setObjectName(u"by_mouse_radioButton")

        self.verticalLayout_4.addWidget(self.by_mouse_radioButton)


        self.verticalLayout_2.addWidget(self.salt_box)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_6)

        self.stackedWidget.addWidget(self.salt_generation_page)
        self.mouse_generation_page = QWidget()
        self.mouse_generation_page.setObjectName(u"mouse_generation_page")
        self.verticalLayout_3 = QVBoxLayout(self.mouse_generation_page)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.header_mouse_label = QLabel(self.mouse_generation_page)
        self.header_mouse_label.setObjectName(u"header_mouse_label")
        self.header_mouse_label.setFont(font)
        self.header_mouse_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.header_mouse_label)

        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_7)

        self.progressBar = QProgressBar(self.mouse_generation_page)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setValue(24)
        self.progressBar.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.progressBar)

        self.stackedWidget.addWidget(self.mouse_generation_page)
        self.final_page = QWidget()
        self.final_page.setObjectName(u"final_page")
        self.verticalLayout_5 = QVBoxLayout(self.final_page)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.header_final_lable = QLabel(self.final_page)
        self.header_final_lable.setObjectName(u"header_final_lable")
        self.header_final_lable.setFont(font)
        self.header_final_lable.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.header_final_lable)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pushButton = QPushButton(self.final_page)
        self.pushButton.setObjectName(u"pushButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(50)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.pushButton.sizePolicy().hasHeightForWidth())
        self.pushButton.setSizePolicy(sizePolicy1)
        self.pushButton.setMinimumSize(QSize(150, 50))

        self.horizontalLayout_2.addWidget(self.pushButton)


        self.verticalLayout_5.addLayout(self.horizontalLayout_2)

        self.verticalSpacer_9 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_9)

        self.progressBar_2 = QProgressBar(self.final_page)
        self.progressBar_2.setObjectName(u"progressBar_2")
        self.progressBar_2.setValue(24)
        self.progressBar_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.progressBar_2)

        self.stackedWidget.addWidget(self.final_page)

        self.gridLayout_3.addWidget(self.stackedWidget, 0, 0, 1, 1)


        self.retranslateUi(new_file_dialog)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(new_file_dialog)
    # setupUi

    def retranslateUi(self, new_file_dialog):
        new_file_dialog.setWindowTitle(QCoreApplication.translate("new_file_dialog", u"Dialog", None))
        self.prev_button.setText(QCoreApplication.translate("new_file_dialog", u"Previous", None))
        self.next_button.setText(QCoreApplication.translate("new_file_dialog", u"Next", None))
        self.header_master_lable.setText(QCoreApplication.translate("new_file_dialog", u"Type master password for this file", None))
        self.master_pswd_lable.setText(QCoreApplication.translate("new_file_dialog", u"Master password", None))
        self.file_name_label.setText(QCoreApplication.translate("new_file_dialog", u"File name", None))
        self.error_lable.setText(QCoreApplication.translate("new_file_dialog", u"Woops... something went wrong", None))
        self.select_parameters.setTitle(QCoreApplication.translate("new_file_dialog", u"Select key parameters", None))
#if QT_CONFIG(tooltip)
        self.low_radioButton.setToolTip(QCoreApplication.translate("new_file_dialog", u"time: 2, memory: 64MB, parallelism: 1", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(whatsthis)
        self.low_radioButton.setWhatsThis("")
#endif // QT_CONFIG(whatsthis)
        self.low_radioButton.setText(QCoreApplication.translate("new_file_dialog", u"low", None))
#if QT_CONFIG(tooltip)
        self.medium_radioButton.setToolTip(QCoreApplication.translate("new_file_dialog", u"time: 3, memory: 128MB, parallelism: 2", None))
#endif // QT_CONFIG(tooltip)
        self.medium_radioButton.setText(QCoreApplication.translate("new_file_dialog", u"medium", None))
#if QT_CONFIG(tooltip)
        self.high_radioButton.setToolTip(QCoreApplication.translate("new_file_dialog", u"time: 4, memory: 256MB, parallelism: 2", None))
#endif // QT_CONFIG(tooltip)
        self.high_radioButton.setText(QCoreApplication.translate("new_file_dialog", u"high", None))
#if QT_CONFIG(tooltip)
        self.ultra_radioButton.setToolTip(QCoreApplication.translate("new_file_dialog", u"time: 6, memory: 512MB, parallelism: 4", None))
#endif // QT_CONFIG(tooltip)
        self.ultra_radioButton.setText(QCoreApplication.translate("new_file_dialog", u"ultra", None))
#if QT_CONFIG(tooltip)
        self.custom_radioButton.setToolTip(QCoreApplication.translate("new_file_dialog", u"set your own Argon parameters", None))
#endif // QT_CONFIG(tooltip)
        self.custom_radioButton.setText(QCoreApplication.translate("new_file_dialog", u"custom (advanced)", None))
        self.warning_lable.setText(QCoreApplication.translate("new_file_dialog", u"Higher means more protection but also more computation time", None))
        self.lineEdit_2.setText("")
        self.header_parameters_label.setText(QCoreApplication.translate("new_file_dialog", u"Select Argon parameters", None))
        self.label_6.setText(QCoreApplication.translate("new_file_dialog", u"Parallelism", None))
        self.label.setText(QCoreApplication.translate("new_file_dialog", u"Time cost", None))
        self.label_5.setText(QCoreApplication.translate("new_file_dialog", u"Memory cost [MB]", None))
        self.salt_box.setTitle(QCoreApplication.translate("new_file_dialog", u"Choose salt generation", None))
        self.by_system_radioButton.setText(QCoreApplication.translate("new_file_dialog", u"by system", None))
        self.by_mouse_radioButton.setText(QCoreApplication.translate("new_file_dialog", u"by mouse movement", None))
        self.header_mouse_label.setText(QCoreApplication.translate("new_file_dialog", u"Drag mouse in random way", None))
        self.progressBar.setFormat("")
        self.header_final_lable.setText(QCoreApplication.translate("new_file_dialog", u"Lock your data", None))
        self.pushButton.setText(QCoreApplication.translate("new_file_dialog", u"Encrypt", None))
        self.progressBar_2.setFormat("")
    # retranslateUi

