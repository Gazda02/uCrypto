# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QMainWindow, QMenu,
    QMenuBar, QSizePolicy, QStatusBar, QTabWidget,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1064, 839)
        self.actionSetLightTheme = QAction(MainWindow)
        self.actionSetLightTheme.setObjectName(u"actionSetLightTheme")
        self.actionSetLightTheme.setCheckable(True)
        self.actionSetLightTheme.setChecked(False)
        self.actionSetDarkTheme = QAction(MainWindow)
        self.actionSetDarkTheme.setObjectName(u"actionSetDarkTheme")
        self.actionSetDarkTheme.setCheckable(True)
        self.actionPassword_manager = QAction(MainWindow)
        self.actionPassword_manager.setObjectName(u"actionPassword_manager")
        self.actionPassword_manager.setCheckable(True)
        self.actionPassword_manager.setChecked(True)
        self.actionSetHighContrastTheme = QAction(MainWindow)
        self.actionSetHighContrastTheme.setObjectName(u"actionSetHighContrastTheme")
        self.actionSetHighContrastTheme.setCheckable(True)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_2 = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.tab_widget = QTabWidget(self.centralwidget)
        self.tab_widget.setObjectName(u"tab_widget")

        self.horizontalLayout_2.addWidget(self.tab_widget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1064, 22))
        self.menuSettings = QMenu(self.menubar)
        self.menuSettings.setObjectName(u"menuSettings")
        self.menuTheme = QMenu(self.menuSettings)
        self.menuTheme.setObjectName(u"menuTheme")
        self.menuTans = QMenu(self.menubar)
        self.menuTans.setObjectName(u"menuTans")
        self.menuAbout = QMenu(self.menubar)
        self.menuAbout.setObjectName(u"menuAbout")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuTans.menuAction())
        self.menubar.addAction(self.menuSettings.menuAction())
        self.menubar.addAction(self.menuAbout.menuAction())
        self.menuSettings.addAction(self.menuTheme.menuAction())
        self.menuTheme.addAction(self.actionSetLightTheme)
        self.menuTheme.addAction(self.actionSetDarkTheme)
        self.menuTheme.addAction(self.actionSetHighContrastTheme)
        self.menuTans.addAction(self.actionPassword_manager)

        self.retranslateUi(MainWindow)

        self.tab_widget.setCurrentIndex(-1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionSetLightTheme.setText(QCoreApplication.translate("MainWindow", u"Light", None))
#if QT_CONFIG(tooltip)
        self.actionSetLightTheme.setToolTip(QCoreApplication.translate("MainWindow", u"Light theme", None))
#endif // QT_CONFIG(tooltip)
        self.actionSetDarkTheme.setText(QCoreApplication.translate("MainWindow", u"Dark", None))
#if QT_CONFIG(tooltip)
        self.actionSetDarkTheme.setToolTip(QCoreApplication.translate("MainWindow", u"Dark theme", None))
#endif // QT_CONFIG(tooltip)
        self.actionPassword_manager.setText(QCoreApplication.translate("MainWindow", u"Password manager", None))
        self.actionSetHighContrastTheme.setText(QCoreApplication.translate("MainWindow", u"High contrast", None))
#if QT_CONFIG(tooltip)
        self.actionSetHighContrastTheme.setToolTip(QCoreApplication.translate("MainWindow", u"High contrast theme", None))
#endif // QT_CONFIG(tooltip)
        self.menuSettings.setTitle(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.menuTheme.setTitle(QCoreApplication.translate("MainWindow", u"Theme", None))
        self.menuTans.setTitle(QCoreApplication.translate("MainWindow", u"Tabs", None))
        self.menuAbout.setTitle(QCoreApplication.translate("MainWindow", u"About", None))
    # retranslateUi

