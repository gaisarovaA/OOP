from PyQt6.QtCore import QObject, pyqtSignal

class Model(QObject):
    changed = pyqtSignal()
    sync_requested = pyqtSignal()
    MIN_VALUE = 0
    MAX_VALUE = 100

    def __init__(self):
        super().__init__()
        self._a = 0
        self._b = 0
        self._c = 0
        self.changed.emit()

    def get_a(self):
        return self._a
    def get_b(self):
        return self._b
    def get_c(self):
        return self._c

    def normalize(self, value): #проверка диапазона
        return max(self.MIN_VALUE, min(int(value), self.MAX_VALUE))

    def update(self, a, b, c):
        if (a, b, c) == (self._a, self._b, self._c):
            return
        self._a, self._b, self._c = a, b, c
        print(f"update: a = {a}, b = {b}, c = {c}")
        self.changed.emit()

    def set_a(self, value):
        value = self.normalize(value)
        self.update(value, max(self._b, value), max(self._c, self._b, value))
    def set_b(self, value):
        value = self.normalize(value)
        old_values = (self._a, self._b, self._c)
        value = max(self._a, min(value, self._c))
        self.update(self._a, value, self._c)
        new_values = (self._a, self._b, self._c)
        if old_values == new_values:
            self.sync_requested.emit()
    def set_c(self, value):
        value = self.normalize(value)
        self.update(min(self._a, value), min(self._b, value), value)