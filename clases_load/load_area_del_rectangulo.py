from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.area_del_rectangulo import EjercicioRectangulo

class DialogoRectangulo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/area_del_rectangulo.ui', self) 
        
        self.btn_calcular.clicked.connect(self.calcular)
        
    def calcular(self):
        ejercicio = EjercicioRectangulo()
        ejercicio.base = float(self.txt_base.text())
        ejercicio.altura = float(self.txt_altura.text())
        resultado = ejercicio.calcular_area()
        self.lbl_resultado.setText(resultado)