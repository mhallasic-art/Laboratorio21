from figuras import *

figuras = [
    Rectangulo(4, 5),
    Triangulo(3, 4, 5, 5),
    Circulo(2)
]

for f in figuras:
    print(type(f).__name__, f.area(), f.perimetro())