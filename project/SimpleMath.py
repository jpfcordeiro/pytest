import math

class SimpleMaths:
    def soma(self, a, b):
        return a + b

    def subtracao(self, a, b):
        return a - b

    def multiplicacao(self, a, b):
        return a * b

    def divisao(self, a, b):
        if b == 0:
            return 0 
        return a / b

    def media(self, a, b):
        return (a + b) / 2

    def raiz_quadrada(self, numero):
        return math.sqrt(numero)