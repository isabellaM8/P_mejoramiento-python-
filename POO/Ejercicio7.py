import math


class Figura:

    def calcular_area(self):
        pass


class Rectangulo(Figura):

    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura


class Triangulo(Figura):

    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return (self.base * self.altura) / 2


class Circulo(Figura):

    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return math.pi * (self.radio ** 2)


if __name__ == "__main__":

    rectangulo = Rectangulo(10, 5)
    triangulo = Triangulo(8, 4)
    circulo = Circulo(3)

    print("Área del rectángulo:", rectangulo.calcular_area())
    print("Área del triángulo:", triangulo.calcular_area())
    print("Área del círculo:", round(circulo.calcular_area(), 2))