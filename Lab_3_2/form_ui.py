# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QMainWindow,
    QSizePolicy, QSlider, QSpinBox, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(703, 444)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.spinBox_B = QSpinBox(self.centralwidget)
        self.spinBox_B.setObjectName(u"spinBox_B")
        self.spinBox_B.setGeometry(QRect(290, 250, 121, 31))
        self.spinBox_B.setMaximum(100)
        self.spinBox_C = QSpinBox(self.centralwidget)
        self.spinBox_C.setObjectName(u"spinBox_C")
        self.spinBox_C.setGeometry(QRect(520, 250, 121, 31))
        self.spinBox_C.setMaximum(100)
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(80, 70, 528, 124))
        font = QFont()
        font.setPointSize(70)
        self.label.setFont(font)
        self.label.setLineWidth(6)
        self.spinBox_A = QSpinBox(self.centralwidget)
        self.spinBox_A.setObjectName(u"spinBox_A")
        self.spinBox_A.setGeometry(QRect(50, 250, 121, 31))
        self.spinBox_A.setMaximum(100)
        self.lineEdit_A = QLineEdit(self.centralwidget)
        self.lineEdit_A.setObjectName(u"lineEdit_A")
        self.lineEdit_A.setGeometry(QRect(50, 200, 121, 26))
        self.lineEdit_B = QLineEdit(self.centralwidget)
        self.lineEdit_B.setObjectName(u"lineEdit_B")
        self.lineEdit_B.setGeometry(QRect(290, 200, 121, 26))
        self.lineEdit_C = QLineEdit(self.centralwidget)
        self.lineEdit_C.setObjectName(u"lineEdit_C")
        self.lineEdit_C.setGeometry(QRect(520, 200, 121, 26))
        self.horizontalSlide_A = QSlider(self.centralwidget)
        self.horizontalSlide_A.setObjectName(u"horizontalSlide_A")
        self.horizontalSlide_A.setGeometry(QRect(50, 300, 131, 16))
        self.horizontalSlide_A.setOrientation(Qt.Orientation.Horizontal)
        self.horizontalSlide_B = QSlider(self.centralwidget)
        self.horizontalSlide_B.setObjectName(u"horizontalSlide_B")
        self.horizontalSlide_B.setGeometry(QRect(290, 300, 131, 16))
        self.horizontalSlide_B.setOrientation(Qt.Orientation.Horizontal)
        self.horizontalSlide_C = QSlider(self.centralwidget)
        self.horizontalSlide_C.setObjectName(u"horizontalSlide_C")
        self.horizontalSlide_C.setGeometry(QRect(520, 300, 131, 16))
        self.horizontalSlide_C.setOrientation(Qt.Orientation.Horizontal)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"A <= B <= C", None))
    # retranslateUi

