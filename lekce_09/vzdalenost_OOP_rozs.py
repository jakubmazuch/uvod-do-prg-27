import math


class Bod:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def vypis(self):
        return f"({self.x}, {self.y})"

    def vzdalenost(self):
        return math.sqrt(self.x**2 + self.y**2)

    def je_pocatek(self):
        return self.x == 0 and self.y == 0

    def popis(self):
        if self.je_pocatek():
            return "Bod je počátek."
        else:
            return f"Bod {self.vypis()}, vzdálenost od počátku: {self.vzdalenost():.2f}"


bod1 = Bod(3, 4)
bod2 = Bod(5, 12)
bod3 = Bod(-2, 5.45)
bod4 = Bod(0, 0)

print(bod1.popis())
print(bod2.popis())
print(bod3.popis())
print(bod4.popis())
