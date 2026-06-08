class EjercicioTriangulo:
    def __init__(self, base=0.0, altura=0.0):
        self.base = base
        self.altura = altura
        
    def calcular_area(self):
        area = (self.base * self.altura) / 2
        
        return f"El área del triángulo es:\n{area} unidades²"