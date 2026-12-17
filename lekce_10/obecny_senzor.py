class Senzor:
    def __init__(self, nazev, jednotka, hodnota):
        self.nazev = nazev
        self.jednotka = jednotka
        self.aktualizuj(hodnota)

    @property
    def hodnota(self):
        return self._hodnota

    def aktualizuj(self, nova_hodnota):
        if not isinstance(nova_hodnota, (int, float)):
            raise TypeError("Hodnota musí být číslo.")
        self._hodnota = nova_hodnota

    def info(self):
        return f"{self.nazev}: {self.hodnota} {self.jednotka}"


senzor1 = Senzor("teplota", "°C", 5.2)
print(senzor1.info())
senzor1.aktualizuj(10.5)
print(senzor1.info())
