# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'file_new_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QDialog,
    QGridLayout, QGroupBox, QHBoxLayout, QLabel,
    QLineEdit, QProgressBar, QPushButton, QRadioButton,
    QSizePolicy, QSlider, QSpacerItem, QStackedWidget,
    QVBoxLayout, QWidget)

class Ui_FileNewDialog(object):
    def setupUi(self, FileNewDialog):
        if not FileNewDialog.objectName():
            FileNewDialog.setObjectName(u"FileNewDialog")
        FileNewDialog.resize(600, 383)
        FileNewDialog.setBaseSize(QSize(600, 400))
        self.gridLayout_3 = QGridLayout(FileNewDialog)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gridLayout_3.setContentsMargins(8, 8, 8, 8)
        self.button_layout = QHBoxLayout()
        self.button_layout.setObjectName(u"button_layout")
        self.prev_button = QPushButton(FileNewDialog)
        self.prev_button.setObjectName(u"prev_button")
        self.prev_button.setEnabled(True)

        self.button_layout.addWidget(self.prev_button)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.button_layout.addItem(self.horizontalSpacer)

        self.next_button = QPushButton(FileNewDialog)
        self.next_button.setObjectName(u"next_button")

        self.button_layout.addWidget(self.next_button)


        self.gridLayout_3.addLayout(self.button_layout, 1, 0, 1, 1)

        self.stackedWidget = QStackedWidget(FileNewDialog)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.master_pswd_page = QWidget()
        self.master_pswd_page.setObjectName(u"master_pswd_page")
        self.verticalLayout_6 = QVBoxLayout(self.master_pswd_page)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(8, 8, 8, 8)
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
        self.master_pswd_edit.setEchoMode(QLineEdit.EchoMode.Password)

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

        self.show_pswd_check_box = QCheckBox(self.master_pswd_page)
        self.show_pswd_check_box.setObjectName(u"show_pswd_check_box")

        self.gridLayout_2.addWidget(self.show_pswd_check_box, 3, 2, 1, 1)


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
        self.verticalLayout_8.setContentsMargins(8, 8, 8, 8)
        self.verticalSpacer_12 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_8.addItem(self.verticalSpacer_12)

        self.select_parameters_box = QGroupBox(self.parameters_page)
        self.select_parameters_box.setObjectName(u"select_parameters_box")
        self.verticalLayout_7 = QVBoxLayout(self.select_parameters_box)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(8, 8, 8, 8)
        self.low_radio_button = QRadioButton(self.select_parameters_box)
        self.parameters_button_group = QButtonGroup(FileNewDialog)
        self.parameters_button_group.setObjectName(u"parameters_button_group")
        self.parameters_button_group.addButton(self.low_radio_button)
        self.low_radio_button.setObjectName(u"low_radio_button")

        self.verticalLayout_7.addWidget(self.low_radio_button)

        self.medium_radio_button = QRadioButton(self.select_parameters_box)
        self.parameters_button_group.addButton(self.medium_radio_button)
        self.medium_radio_button.setObjectName(u"medium_radio_button")

        self.verticalLayout_7.addWidget(self.medium_radio_button)

        self.high_radio_button = QRadioButton(self.select_parameters_box)
        self.parameters_button_group.addButton(self.high_radio_button)
        self.high_radio_button.setObjectName(u"high_radio_button")

        self.verticalLayout_7.addWidget(self.high_radio_button)

        self.ultra_radio_button = QRadioButton(self.select_parameters_box)
        self.parameters_button_group.addButton(self.ultra_radio_button)
        self.ultra_radio_button.setObjectName(u"ultra_radio_button")

        self.verticalLayout_7.addWidget(self.ultra_radio_button)

        self.custom_radio_button = QRadioButton(self.select_parameters_box)
        self.parameters_button_group.addButton(self.custom_radio_button)
        self.custom_radio_button.setObjectName(u"custom_radio_button")

        self.verticalLayout_7.addWidget(self.custom_radio_button)


        self.verticalLayout_8.addWidget(self.select_parameters_box)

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
        self.gridLayout_4.setContentsMargins(8, 8, 8, 8)
        self.parallelism_slider = QSlider(self.custom_parameters_page)
        self.parallelism_slider.setObjectName(u"parallelism_slider")
        self.parallelism_slider.setMinimum(1)
        self.parallelism_slider.setMaximum(10)
        self.parallelism_slider.setOrientation(Qt.Orientation.Horizontal)
        self.parallelism_slider.setTickInterval(1)

        self.gridLayout_4.addWidget(self.parallelism_slider, 9, 1, 1, 1)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer_8, 0, 0, 1, 1)

        self.memory_cost_edit = QLineEdit(self.custom_parameters_page)
        self.memory_cost_edit.setObjectName(u"memory_cost_edit")
        self.memory_cost_edit.setMaximumSize(QSize(55, 16777215))

        self.gridLayout_4.addWidget(self.memory_cost_edit, 6, 2, 1, 1)

        self.parallelism_edit = QLineEdit(self.custom_parameters_page)
        self.parallelism_edit.setObjectName(u"parallelism_edit")
        self.parallelism_edit.setMaximumSize(QSize(55, 16777215))

        self.gridLayout_4.addWidget(self.parallelism_edit, 9, 2, 1, 1)

        self.verticalSpacer_16 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout_4.addItem(self.verticalSpacer_16, 4, 1, 1, 1)

        self.verticalSpacer_14 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_4.addItem(self.verticalSpacer_14, 10, 1, 1, 1)

        self.time_cost_edit = QLineEdit(self.custom_parameters_page)
        self.time_cost_edit.setObjectName(u"time_cost_edit")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(10)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.time_cost_edit.sizePolicy().hasHeightForWidth())
        self.time_cost_edit.setSizePolicy(sizePolicy)
        self.time_cost_edit.setMaximumSize(QSize(55, 16777215))

        self.gridLayout_4.addWidget(self.time_cost_edit, 3, 2, 1, 1)

        self.memory_cost_slider = QSlider(self.custom_parameters_page)
        self.memory_cost_slider.setObjectName(u"memory_cost_slider")
        self.memory_cost_slider.setMinimum(8)
        self.memory_cost_slider.setMaximum(2048)
        self.memory_cost_slider.setOrientation(Qt.Orientation.Horizontal)
        self.memory_cost_slider.setTickInterval(8)

        self.gridLayout_4.addWidget(self.memory_cost_slider, 6, 1, 1, 1)

        self.verticalSpacer_15 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout_4.addItem(self.verticalSpacer_15, 7, 1, 1, 1)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_4.addItem(self.horizontalSpacer_7, 0, 3, 1, 1)

        self.time_cost_slider = QSlider(self.custom_parameters_page)
        self.time_cost_slider.setObjectName(u"time_cost_slider")
        self.time_cost_slider.setMinimum(1)
        self.time_cost_slider.setMaximum(10)
        self.time_cost_slider.setOrientation(Qt.Orientation.Horizontal)
        self.time_cost_slider.setTickInterval(1)

        self.gridLayout_4.addWidget(self.time_cost_slider, 3, 1, 1, 1)

        self.parallelism_label = QLabel(self.custom_parameters_page)
        self.parallelism_label.setObjectName(u"parallelism_label")

        self.gridLayout_4.addWidget(self.parallelism_label, 8, 1, 1, 1)

        self.time_cost_label = QLabel(self.custom_parameters_page)
        self.time_cost_label.setObjectName(u"time_cost_label")

        self.gridLayout_4.addWidget(self.time_cost_label, 2, 1, 1, 1)

        self.memory_cost_label = QLabel(self.custom_parameters_page)
        self.memory_cost_label.setObjectName(u"memory_cost_label")

        self.gridLayout_4.addWidget(self.memory_cost_label, 5, 1, 1, 1)

        self.verticalSpacer_17 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.gridLayout_4.addItem(self.verticalSpacer_17, 1, 1, 1, 1)

        self.header_parameters_label = QLabel(self.custom_parameters_page)
        self.header_parameters_label.setObjectName(u"header_parameters_label")
        self.header_parameters_label.setFont(font)
        self.header_parameters_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_4.addWidget(self.header_parameters_label, 0, 1, 1, 2)

        self.stackedWidget.addWidget(self.custom_parameters_page)
        self.salt_generation_page = QWidget()
        self.salt_generation_page.setObjectName(u"salt_generation_page")
        self.verticalLayout_2 = QVBoxLayout(self.salt_generation_page)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(8, 8, 8, 8)
        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_3)

        self.select_salt_box = QGroupBox(self.salt_generation_page)
        self.select_salt_box.setObjectName(u"select_salt_box")
        self.select_salt_box.setFlat(False)
        self.select_salt_box.setCheckable(False)
        self.verticalLayout_4 = QVBoxLayout(self.select_salt_box)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(8, 8, 8, -1)
        self.by_system_radio_button = QRadioButton(self.select_salt_box)
        self.salt_button_group = QButtonGroup(FileNewDialog)
        self.salt_button_group.setObjectName(u"salt_button_group")
        self.salt_button_group.addButton(self.by_system_radio_button)
        self.by_system_radio_button.setObjectName(u"by_system_radio_button")

        self.verticalLayout_4.addWidget(self.by_system_radio_button)

        self.by_mouse_radio_button = QRadioButton(self.select_salt_box)
        self.salt_button_group.addButton(self.by_mouse_radio_button)
        self.by_mouse_radio_button.setObjectName(u"by_mouse_radio_button")

        self.verticalLayout_4.addWidget(self.by_mouse_radio_button)


        self.verticalLayout_2.addWidget(self.select_salt_box)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_6)

        self.stackedWidget.addWidget(self.salt_generation_page)
        self.mouse_generation_page = QWidget()
        self.mouse_generation_page.setObjectName(u"mouse_generation_page")
        self.verticalLayout_3 = QVBoxLayout(self.mouse_generation_page)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(8, 8, 8, 8)
        self.header_mouse_label = QLabel(self.mouse_generation_page)
        self.header_mouse_label.setObjectName(u"header_mouse_label")
        self.header_mouse_label.setFont(font)
        self.header_mouse_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.header_mouse_label)

        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_7)

        self.progress_bar = QProgressBar(self.mouse_generation_page)
        self.progress_bar.setObjectName(u"progress_bar")
        self.progress_bar.setValue(0)
        self.progress_bar.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.progress_bar)

        self.stackedWidget.addWidget(self.mouse_generation_page)
        self.final_page = QWidget()
        self.final_page.setObjectName(u"final_page")
        self.verticalLayout_5 = QVBoxLayout(self.final_page)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(8, 8, 8, 8)
        self.header_final_lable = QLabel(self.final_page)
        self.header_final_lable.setObjectName(u"header_final_lable")
        self.header_final_lable.setFont(font)
        self.header_final_lable.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.header_final_lable)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer)

        self.encrypt_button_layout = QHBoxLayout()
        self.encrypt_button_layout.setObjectName(u"encrypt_button_layout")
        self.encrypt_button = QPushButton(self.final_page)
        self.encrypt_button.setObjectName(u"encrypt_button")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(50)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.encrypt_button.sizePolicy().hasHeightForWidth())
        self.encrypt_button.setSizePolicy(sizePolicy1)
        self.encrypt_button.setMinimumSize(QSize(150, 50))

        self.encrypt_button_layout.addWidget(self.encrypt_button)


        self.verticalLayout_5.addLayout(self.encrypt_button_layout)

        self.verticalSpacer_9 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_5.addItem(self.verticalSpacer_9)

        self.encrypt_progress_bar = QProgressBar(self.final_page)
        self.encrypt_progress_bar.setObjectName(u"encrypt_progress_bar")
        self.encrypt_progress_bar.setValue(0)
        self.encrypt_progress_bar.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.encrypt_progress_bar)

        self.stackedWidget.addWidget(self.final_page)

        self.gridLayout_3.addWidget(self.stackedWidget, 0, 0, 1, 1)

        QWidget.setTabOrder(self.file_name_edit, self.master_pswd_edit)
        QWidget.setTabOrder(self.master_pswd_edit, self.show_pswd_check_box)
        QWidget.setTabOrder(self.show_pswd_check_box, self.low_radio_button)
        QWidget.setTabOrder(self.low_radio_button, self.medium_radio_button)
        QWidget.setTabOrder(self.medium_radio_button, self.high_radio_button)
        QWidget.setTabOrder(self.high_radio_button, self.ultra_radio_button)
        QWidget.setTabOrder(self.ultra_radio_button, self.custom_radio_button)
        QWidget.setTabOrder(self.custom_radio_button, self.time_cost_edit)
        QWidget.setTabOrder(self.time_cost_edit, self.memory_cost_edit)
        QWidget.setTabOrder(self.memory_cost_edit, self.parallelism_edit)
        QWidget.setTabOrder(self.parallelism_edit, self.by_system_radio_button)
        QWidget.setTabOrder(self.by_system_radio_button, self.by_mouse_radio_button)
        QWidget.setTabOrder(self.by_mouse_radio_button, self.encrypt_button)
        QWidget.setTabOrder(self.encrypt_button, self.next_button)
        QWidget.setTabOrder(self.next_button, self.prev_button)
        QWidget.setTabOrder(self.prev_button, self.time_cost_slider)
        QWidget.setTabOrder(self.time_cost_slider, self.parallelism_slider)
        QWidget.setTabOrder(self.parallelism_slider, self.memory_cost_slider)

        self.retranslateUi(FileNewDialog)

        self.stackedWidget.setCurrentIndex(4)


        QMetaObject.connectSlotsByName(FileNewDialog)
    # setupUi

    def retranslateUi(self, FileNewDialog):
        FileNewDialog.setWindowTitle(QCoreApplication.translate("FileNewDialog", u"Dialog", None))
        self.prev_button.setText(QCoreApplication.translate("FileNewDialog", u"Previous", None))
        self.prev_button.setProperty(u"variant", QCoreApplication.translate("FileNewDialog", u"secondary", None))
        self.next_button.setText(QCoreApplication.translate("FileNewDialog", u"Next", None))
        self.next_button.setProperty(u"variant", QCoreApplication.translate("FileNewDialog", u"primary", None))
        self.header_master_lable.setText(QCoreApplication.translate("FileNewDialog", u"Type master password", None))
        self.master_pswd_lable.setText(QCoreApplication.translate("FileNewDialog", u"Master password", None))
        self.file_name_label.setText(QCoreApplication.translate("FileNewDialog", u"File name", None))
        self.show_pswd_check_box.setText(QCoreApplication.translate("FileNewDialog", u"show", None))
        self.error_lable.setText(QCoreApplication.translate("FileNewDialog", u"Woops... something went wrong", None))
        self.select_parameters_box.setTitle(QCoreApplication.translate("FileNewDialog", u"Select key parameters", None))
#if QT_CONFIG(tooltip)
        self.low_radio_button.setToolTip(QCoreApplication.translate("FileNewDialog", u"time: 2, memory: 64MB, parallelism: 1", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(whatsthis)
        self.low_radio_button.setWhatsThis("")
#endif // QT_CONFIG(whatsthis)
        self.low_radio_button.setText(QCoreApplication.translate("FileNewDialog", u"low", None))
#if QT_CONFIG(tooltip)
        self.medium_radio_button.setToolTip(QCoreApplication.translate("FileNewDialog", u"time: 3, memory: 128MB, parallelism: 2", None))
#endif // QT_CONFIG(tooltip)
        self.medium_radio_button.setText(QCoreApplication.translate("FileNewDialog", u"medium", None))
#if QT_CONFIG(tooltip)
        self.high_radio_button.setToolTip(QCoreApplication.translate("FileNewDialog", u"time: 4, memory: 256MB, parallelism: 2", None))
#endif // QT_CONFIG(tooltip)
        self.high_radio_button.setText(QCoreApplication.translate("FileNewDialog", u"high", None))
#if QT_CONFIG(tooltip)
        self.ultra_radio_button.setToolTip(QCoreApplication.translate("FileNewDialog", u"time: 6, memory: 512MB, parallelism: 4", None))
#endif // QT_CONFIG(tooltip)
        self.ultra_radio_button.setText(QCoreApplication.translate("FileNewDialog", u"ultra", None))
#if QT_CONFIG(tooltip)
        self.custom_radio_button.setToolTip(QCoreApplication.translate("FileNewDialog", u"set your own Argon parameters", None))
#endif // QT_CONFIG(tooltip)
        self.custom_radio_button.setText(QCoreApplication.translate("FileNewDialog", u"custom (advanced)", None))
        self.warning_lable.setText(QCoreApplication.translate("FileNewDialog", u"Higher means more protection but also more computation time", None))
        self.memory_cost_edit.setText("")
        self.parallelism_label.setText(QCoreApplication.translate("FileNewDialog", u"Parallelism", None))
        self.time_cost_label.setText(QCoreApplication.translate("FileNewDialog", u"Time cost", None))
        self.memory_cost_label.setText(QCoreApplication.translate("FileNewDialog", u"Memory cost [MB]", None))
        self.header_parameters_label.setText(QCoreApplication.translate("FileNewDialog", u"Select Argon parameters", None))
        self.select_salt_box.setTitle(QCoreApplication.translate("FileNewDialog", u"Choose salt generation", None))
        self.by_system_radio_button.setText(QCoreApplication.translate("FileNewDialog", u"by system", None))
        self.by_mouse_radio_button.setText(QCoreApplication.translate("FileNewDialog", u"by mouse movement", None))
        self.header_mouse_label.setText(QCoreApplication.translate("FileNewDialog", u"Drag mouse in random way", None))
        self.progress_bar.setFormat("")
        self.header_final_lable.setText(QCoreApplication.translate("FileNewDialog", u"Lock your data", None))
        self.encrypt_button.setText(QCoreApplication.translate("FileNewDialog", u"Encrypt", None))
        self.encrypt_button.setProperty(u"variant", QCoreApplication.translate("FileNewDialog", u"primary", None))
        self.encrypt_progress_bar.setFormat("")
    # retranslateUi

