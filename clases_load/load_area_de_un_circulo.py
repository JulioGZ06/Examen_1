from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.area_de_un_circulo import EjercicioCirculo 

class DialogoCirculo(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/area_de_un_circulo.ui', self) 
        
        self.btn_calcular.clicked.connect(self.calcular)
        
    def calcular(self):
        ejercicio = EjercicioCirculo()
        ejercicio.radio = float(self.txt_radio.text())
        resultado = ejercicio.calcular_area()
        self.lbl_resultado.setText(resultado)