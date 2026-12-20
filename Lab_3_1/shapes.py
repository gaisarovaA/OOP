from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QPainter, QPen, QPolygonF
from math import hypot

from shape import CShape

class CRectangle(CShape):
    def __init__(self, x, y, width=100.0, height=60.0):
        super().__init__(x, y, width, height)

    def contains(self, point):
        return self.bounding_rect().contains(point)

    def draw(self, painter: QPainter):
        self._prepare_painter(painter)
        painter.drawRect(self.bounding_rect())
        self._draw_bounding_rect(painter)

class CSquare(CRectangle):
    def __init__(self, x, y, side=60.0):
        super().__init__(x, y, side, side)

class CEllipse(CShape):
    def __init__(self, x, y, width=100.0, height=60.0):
        super().__init__(x, y, width, height)

    def contains(self, point):
        rx = self.get_width()/2.0
        ry = self.get_height()/2.0
        dx = (point.x() - self.get_x() - rx) / rx
        dy = (point.y() - self.get_y() - ry) / ry
        return dx * dx + dy * dy <= 1.0

    def draw(self, painter: QPainter):
        self._prepare_painter(painter)
        painter.drawEllipse(self.bounding_rect())
        self._draw_bounding_rect(painter)

class CCircle(CEllipse):
    def __init__(self, x, y, radius=30.0): # x и y - координаты центра круга
        super().__init__(x - radius, y - radius, radius * 2.0, radius * 2.0)

    @property
    def radius(self):
        return self.get_width()/2.0

class CTriangle(CShape):
    def __init__(self, x, y, width=80.0, height=70.0):
        super().__init__(x, y, width, height)

    def _polygon(self):
        return QPolygonF([
            QPointF(self.get_x() + self.get_width() / 2.0, self.get_y()),
            QPointF(self.get_x() + self.get_width(), self.get_y() + self.get_height()),
            QPointF(self.get_x(), self.get_y() + self.get_height())
        ])

    def contains(self, point):
        return self._polygon().containsPoint(point, Qt.FillRule.OddEvenFill)

    def draw(self, painter: QPainter):
        self._prepare_painter(painter)
        painter.drawPolygon(self._polygon())
        self._draw_bounding_rect(painter)


class CLine(CShape):
    LENGTH = 100.0
    HEIGHT = 60.0

    def __init__(self, x, y):
        super().__init__(x, y, self.LENGTH, self.HEIGHT)

    def contains(self, point):
        x1 = self.get_x()
        y1 = self.get_y()
        x2 = self.get_x() + self.get_width()
        y2 = self.get_y() + self.get_height()

        dx = x2 - x1
        dy = y2 - y1
        length_squared = dx * dx + dy * dy

        t = ((point.x() - x1)*dx + (point.y() - y1)*dy) / length_squared
        t = max(0.0, min(1.0, t))

        nearest_x = x1 + t * dx
        nearest_y = y1 + t * dy
        distance = hypot(point.x() - nearest_x, point.y() - nearest_y)
        return distance <= 0.5

    def draw(self, painter: QPainter):
        painter.save()
        pen = QPen(self.get_color())
        pen.setWidthF(2.0 if self.is_selected() else 1.0)
        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawLine(
            QPointF(self.get_x(), self.get_y()),
            QPointF(self.get_x() + self.get_width(), self.get_y() + self.get_height()))
        painter.restore()
        self._draw_bounding_rect(painter)
