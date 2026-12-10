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


bod1 = Bod(3, 4)
bod2 = Bod(5, 12)
bod3 = Bod(-2, 5.45)
bod4 = Bod(0, 0)

print(bod1.vypis(), bod1.vzdalenost(), bod1.je_pocatek())
print(bod2.vypis(), bod2.vzdalenost(), bod2.je_pocatek())
print(bod3.vypis(), bod3.vzdalenost(), bod3.je_pocatek())
print(bod4.vypis(), bod4.vzdalenost(), bod4.je_pocatek())
