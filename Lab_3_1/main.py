import sys
from PyQt6.QtCore import Qt
from PyQt6 import QtWidgets
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QColorDialog

from shapes import CCircle, CRectangle, CSquare, CEllipse, CTriangle, CLine
from storage import MyStorage

class Canvas(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.storage = MyStorage()
        self.tool = "select"

        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setMinimumSize(300, 300)

    def set_tool(self, tool):
        self.tool = tool
        self.setFocus()

    def mousePressEvent(self, event):
        if event.button() != Qt.MouseButton.LeftButton:
            return
        point = event.position()
        if self.tool == "select":
            objects = self.storage.find_all_at(point)
            ctrl_pressed = bool(event.modifiers() & Qt.KeyboardModifier.ControlModifier)
            if ctrl_pressed:
                for object in objects:
                    object.toggle_selected()
            else:
                self.storage.clear_selection()
                for object in objects:
                    object.set_selected(True)
        else:
            shape = None
            if self.tool == "circle":
                shape = CCircle(point.x(), point.y())
            elif self.tool == "rectangle":
                shape = CRectangle(point.x(), point.y())
            elif self.tool == "square":
                shape = CSquare(point.x(), point.y())
            elif self.tool == "ellipse":
                shape = CEllipse(point.x(), point.y())
            elif self.tool == "triangle":
                shape = CTriangle(point.x(), point.y())
            elif self.tool == "line":
                shape = CLine(point.x(), point.y())
            if shape is not None:
                self.storage.clear_selection()
                self.storage.add(shape)
                shape.set_selected(True)
        self.update()
        self.setFocus()

    def keyPressEvent(self, event):
        selected = self.storage.get_selected()
        if event.key() == Qt.Key.Key_Delete:
            self.storage.remove_selected()
        # Ctrl+A обрабатываем до остальных сочетаний с Ctrl
        elif (event.key() == Qt.Key.Key_A and event.modifiers() & Qt.KeyboardModifier.ControlModifier):
            for shape in self.storage:
                shape.set_selected(True)
        elif (event.modifiers() & Qt.KeyboardModifier.ControlModifier):
            if event.key() == Qt.Key.Key_Up:
                factor = 1.1
            elif event.key() == Qt.Key.Key_Down:
                factor = 0.9
            else:
                super().keyPressEvent(event)
                return
            for shape in selected:
                shape.resize(factor, float(self.width()), float(self.height()))

        elif event.key() in (Qt.Key.Key_Left, Qt.Key.Key_Right, Qt.Key.Key_Up, Qt.Key.Key_Down):
            dx = 0.0
            dy = 0.0
            if event.key() == Qt.Key.Key_Left:
                dx = -5.0
            elif event.key() == Qt.Key.Key_Right:
                dx = 5.0
            elif event.key() == Qt.Key.Key_Up:
                dy = -5.0
            elif event.key() == Qt.Key.Key_Down:
                dy = 5.0
            for shape in selected:
                shape.move(dx, dy, float(self.width()), float(self.height()))
        else:
            super().keyPressEvent(event)
            return
        self.update()

    def choose_color(self):
        selected = self.storage.get_selected()
        if not selected:
            return
        color = QColorDialog.getColor(QColor("black"), self, "Выбор цвета")
        if color.isValid():
            for shape in selected:
                shape.set_color(color)
            self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        for shape in self.storage:
            shape.draw(painter)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.update()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Визуальный редактор")
        self.resize(800, 600)

        self.canvas = Canvas(self)
        self.setCentralWidget(self.canvas)

        menubar = self.menuBar()

        file_menu = menubar.addMenu("Файл")
        action_exit = file_menu.addAction("Выход")
        action_exit.triggered.connect(self.close)
        help_menu = menubar.addMenu("Справка")
        action_about = help_menu.addAction("О программе")
        action_about.triggered.connect(self.show_about)
        
        toolbar = self.addToolBar("Инструменты")

        tools = [
            ("Выбор", "select"),
            ("Круг", "circle"),
            ("Прямоугольник", "rectangle"),
            ("Квадрат", "square"),
            ("Эллипс", "ellipse"),
            ("Треугольник", "triangle"),
            ("Отрезок", "line")
        ]

        for title, tool in tools:
            action = toolbar.addAction(title)
            action.triggered.connect(lambda checked=False, tool=tool: self.canvas.set_tool(tool))
        toolbar.addSeparator()

        action_color = toolbar.addAction("Цвет")
        action_color.triggered.connect(self.canvas.choose_color)

    def show_about(self):
        QtWidgets.QMessageBox.information(self, "О программе", "Лабораторная работа №4\nВизуальный редактор")

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
