from PyQt5.QtWidgets import QMainWindow
from PyQt5 import uic

from clases_load.load_area_del_triangulo import DialogoTriangulo
from clases_load.load_area_del_rectangulo import DialogoRectangulo
from clases_load.load_area_de_un_circulo import DialogoCirculo


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/menu_principal.ui', self)
        
        self.actionArea_del_triangulo.triggered.connect(self.abrir_ejercicio_triangulo)
        self.actionArea_del_rectangulo.triggered.connect(self.abrir_ejercicio_rectangulo)
        self.actionArea_de_un_circulo.triggered.connect(self.abrir_ejercicio_circulo)
        
        self.actionSalir.triggered.connect(self.close)
        
    def abrir_ejercicio_triangulo(self):
        dialogo = DialogoTriangulo()
        dialogo.exec_()
        
    def abrir_ejercicio_rectangulo(self):
        dialogo = DialogoRectangulo()
        dialogo.exec_()
        
    def abrir_ejercicio_circulo(self):
        dialogo = DialogoCirculo()
        dialogo.exec_()