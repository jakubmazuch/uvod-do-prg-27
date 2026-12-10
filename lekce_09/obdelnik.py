class Obdelnik:
    def __init__(self, sirka, vyska):
        if sirka <= 0 or vyska <= 0:
            raise ValueError("Rozměry musí být kladné.")
        self.sirka = sirka
        self.vyska = vyska

    def obsah(self):
        return self.sirka * self.vyska

    def obvod(self):
        return 2*(self.vyska + self.sirka)

    def je_ctverec(self):
        return self.sirka == self.vyska

    def popis(self):
        return (f"Rozměry: {self.sirka} × {self.vyska}, "
                f"obsah: {self.obsah()}, "
                f"obvod: {self.obvod()},")


obd1 = Obdelnik(5, 3)
obd2 = Obdelnik(4, 4)
obd3 = Obdelnik(10, 8)
for obdelnik in [obd1, obd2, obd3]:
    print(obdelnik.popis())
    print(obdelnik.je_ctverec())
