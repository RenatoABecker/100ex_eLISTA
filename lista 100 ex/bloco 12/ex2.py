class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
        
    def calcular_area(self):
        return self.base * self.altura
        
    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)

meu_retangulo = Retangulo(base=10, altura=5)

print(f"Área: {meu_retangulo.calcular_area()}")
print(f"Perímetro: {meu_retangulo.calcular_perimetro()}")