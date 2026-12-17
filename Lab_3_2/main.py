from PyQt6 import QtWidgets
from form import Ui_MainWindow
from model import Model
import sys

class mywindow(QtWidgets.QMainWindow):
    def __init__(self):
        super(mywindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.resize(700, 400)
        self.model = Model()
        self.model.changed.connect(self.update_view)
        self.model.sync_requested.connect(self.update_view)
        self.update_view()

        self.ui.lineEdit_A.editingFinished.connect(self.set_a)
        self.ui.spinBox_A.valueChanged.connect(self.model.set_a)
        self.ui.horizontalSlide_A.valueChanged.connect(self.model.set_a)

        self.ui.lineEdit_B.editingFinished.connect(self.set_b)
        self.ui.spinBox_B.valueChanged.connect(self.model.set_b)
        self.ui.horizontalSlide_B.valueChanged.connect(self.model.set_b)

        self.ui.lineEdit_C.editingFinished.connect(self.set_c)
        self.ui.spinBox_C.valueChanged.connect(self.model.set_c)
        self.ui.horizontalSlide_C.valueChanged.connect(self.model.set_c)

    def set_a(self):
        self.check_type(self.ui.lineEdit_A.text(), self.model.set_a)

    def set_b(self):
        self.check_type(self.ui.lineEdit_B.text(), self.model.set_b)

    def set_c(self):
        self.check_type(self.ui.lineEdit_C.text(), self.model.set_c)

    def check_type(self, text, setter):
        try:
            value = int(text.strip())
        except ValueError:
            self.update_view()
            return
        setter(value)
        self.update_view()
        
    def update_view(self):
        a = self.model.get_a()
        b = self.model.get_b()
        c = self.model.get_c()

        self.ui.lineEdit_A.setText(str(a))
        self.ui.spinBox_A.setValue(a)
        self.ui.horizontalSlide_A.setValue(a)
        
        self.ui.lineEdit_B.setText(str(b))
        self.ui.spinBox_B.setValue(b)
        self.ui.horizontalSlide_B.setValue(b)

        self.ui.lineEdit_C.setText(str(c))
        self.ui.spinBox_C.setValue(c)
        self.ui.horizontalSlide_C.setValue(c)

app = QtWidgets.QApplication([])
application = mywindow()
application.show()
sys.exit(app.exec())