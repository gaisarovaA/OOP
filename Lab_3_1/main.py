import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget

from circle import CCircle
from storage import MyStorage

class CircleCanvas(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.storage = MyStorage()
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus) #разрешить области получать события клавиатуры
        self.setMinimumSize(300, 300)

    def mousePressEvent(self, event):
        if event.button() != Qt.MouseButton.LeftButton:
            return
        point = event.position().toPoint()
        circles = self.storage.find_all_at(point)
        ctrl_pressed = bool(event.modifiers() == Qt.KeyboardModifier.ControlModifier)
        if circles:
            if ctrl_pressed: #ctrl и щелчок: переключаем выбор найденных кругов
                for circle in circles:
                    circle.toggle_selected()
            else:
                # Обычный щелчок: выбираем круги под курсором
                self.storage.clear_selection()
                for circle in circles:
                    circle.set_selected(True)
        else:
            if not ctrl_pressed:
                # щелчок по пустому месту снимает выделение и создаёт новый круг
                self.storage.clear_selection()
                self.storage.add(CCircle(point.x(), point.y()))
        self.update()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Delete:
            self.storage.remove_selected()
            self.update()
        else:
            super().keyPressEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        for circle in self.storage:
            circle.draw(painter)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.update()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Круги на форме")
        self.resize(500, 500)
        self.canvas = CircleCanvas(self)
        self.setCentralWidget(self.canvas)

app = QApplication(sys.argv)

window = MainWindow()
window.show()

sys.exit(app.exec())
