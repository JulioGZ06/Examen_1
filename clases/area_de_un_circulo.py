import math

class EjercicioCirculo:
    def __init__(self, radio=0.0):
        self.radio = radio
        
    def calcular_area(self):
        area = math.pi * (self.radio ** 2)
        area_redondeada = round(area, 2)
        return f"El área del círculo es:\n{area_redondeada} unidades²"