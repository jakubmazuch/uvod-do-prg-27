from obecny_senzor import Senzor


class TeplotniSenzor(Senzor):
    def __init__(self, nazev, hodnota):
        super().__init__(nazev, "°C", hodnota)

    def je_mraz(self):
        return self.hodnota < 0

    def info(self):
        text = super().info()
        if self.je_mraz():
            text += "- mráz"
        return text


teplomer1 = TeplotniSenzor("Vzduch", -2.4)
teplomer2 = TeplotniSenzor("Půda", 3.8)

print(teplomer1.info())
print(teplomer2.info())
try:
    teplomer1.aktualizuj("advshjldcahbklabjdc")
except TypeError as chyba:
    print(chyba)
