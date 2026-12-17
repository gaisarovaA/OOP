from PyQt6.QtCore import QPoint, Qt
from PyQt6.QtGui import QPainter, QPen, QBrush, QColor

class CCircle:
    radius = 30
    def __init__(self, x, y):
        self.__x = x
        self.__y = y
        self.__selected = False
    def contains(self, point: QPoint):
        dx = point.x() - self.__x
        dy = point.y() - self.__y
        return dx*dx + dy*dy <= self.radius*self.radius
    def set_selected(self, selected):
        self.__selected = selected
    def toggle_selected(self):
        self.__selected = not self.__selected
    def is_selected(self):
        return self.__selected
    def draw(self, painter: QPainter):
        pen = QPen()
        pen.setWidth(2)
        if self.__selected:
            painter.setBrush(QBrush(QColor(0, 255, 0)))
        else:
            painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(pen)
        painter.drawEllipse(self.__x - self.radius, self.__y - self.radius, self.radius * 2, self.radius * 2)
