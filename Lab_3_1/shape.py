from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QPen, QBrush, QColor
from abc import ABC, abstractmethod

class CShape(ABC):
    MIN_SIZE = 20.0
    def __init__(self, x, y, width, height):
        self.__x = float(x)
        self.__y = float(y)
        self.__width = float(width)
        self.__height = float(height)
        self.__selected = False
        self.__color = QColor("gray")

    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    def get_width(self):
        return self.__width

    def get_height(self):
        return self.__height

    def get_color(self):
        return self.__color
    
    def set_color(self, color):
            self.__color = QColor(color)
    
    def set_selected(self, value):
        self.__selected = bool(value)
    
    def is_selected(self):
        return self.__selected
    
    @abstractmethod
    def draw(self, painter):
        pass

    @abstractmethod
    def contains(self, point):
        pass

    def toggle_selected(self):
        self.__selected = not self.__selected

    def bounding_rect(self):
        return QRectF(self.__x, self.__y, self.__width, self.__height)

    def _set_size(self, width, height):
        self.__width = float(width)
        self.__height = float(height)

    def _set_position(self, x, y):
        self.__x = float(x)
        self.__y = float(y)

    def move(self, dx, dy, canvas_width, canvas_height): #переместить фигуру, не выходя за границы рабочей зоны
        max_x = max(0.0, canvas_width - self.__width)
        max_y = max(0.0, canvas_height - self.__height)
        self.__x = max(0.0, min(self.__x + dx, max_x))
        self.__y = max(0.0, min(self.__y + dy, max_y))

    def resize(self, factor, canvas_width, canvas_height):
        if factor <= 0: #коэффициент изменения размера: factor = 0.9 - уменьшаем на 10%, factor = 1.1 - увеличиваем на 10%, иначе не изменяем
            return
        width = self.__width * factor
        height = self.__height * factor
        if (width >= self.MIN_SIZE and height >= self.MIN_SIZE and self.__x + width <= canvas_width and self.__y + height <= canvas_height):
            self._set_size(width, height)

    def _prepare_painter(self, painter):
        pen = QPen(self.__color)
        pen.setWidthF(2.0 if self.__selected else 1.0)
        painter.setPen(pen)

        if self.__selected:
            painter.setBrush(QBrush(QColor("lightgreen")))
        else:
            painter.setBrush(QBrush(self.get_color()))

    def _draw_bounding_rect(self, painter):
        if self.__selected:
            painter.save()
            pen = QPen(QColor("green"))
            pen.setWidthF(1.0)
            pen.setStyle(Qt.PenStyle.DashLine)
            painter.setPen(pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawRect(self.bounding_rect())

            painter.restore()
