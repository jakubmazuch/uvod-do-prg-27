from obecny_senzor import Senzor


class Srazkomer(Senzor):
    def __init__(self, nazev, hodnota):
        super().__init__(nazev, "mm", hodnota)

    def aktualizuj(self, nova_hodnota):
        if not isinstance(nova_hodnota, (int, float)):
            raise TypeError("Hodnota musí být číslo.")
        if nova_hodnota < 0:
            raise ValueError("Srážky nemohou být záporné.")
        super().aktualizuj(nova_hodnota)

    def je_dest(self):
        return self.hodnota > 0


srazkomer1 = Srazkomer("Srážky", 5.1)
srazkomer2 = Srazkomer("Srážky", 7.5)

try:
    srazkomer1.aktualizuj(-5)
except ValueError as chyba:
    print(chyba)

try:
    srazkomer1.aktualizuj("text")
except TypeError as chyba:
    print(chyba)

print(srazkomer1.info())
print(srazkomer2.info())
