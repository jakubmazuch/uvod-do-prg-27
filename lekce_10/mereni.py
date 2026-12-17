class Mereni:
    def __init__(self, stanice, teplota, srazky):
        self.stanice = stanice
        self.teplota = teplota
        self.srazky = srazky

    def popis(self):
        return f"{self.stanice}: {self.teplota} °C | {self.srazky} mm"

    def je_mraz(self):
        return self.teplota < 0

    def je_destivo(self):
        return self.srazky > 0

    def zmen_teplotu(self, nova_teplota):
        self.teplota = nova_teplota


mereni = [
    Mereni("Praha", 4.2, 0),
    Mereni("Kolín", -3.8, 0.1),
    Mereni("Plzeň", 4.1, 0),
    Mereni("Mělník", 5.4, 0.002),
    Mereni("Brloh", 7.4, 2.4)
]

mereni[2].zmen_teplotu(-0.777)

for zaznam in mereni:
    print(zaznam.popis())
print("-------------------------------------")
for zaznam in mereni:
    if zaznam.je_mraz():
        print(zaznam.popis())
print("-------------------------------------")
soucetTeplot = 0
soucetSrazek = 0
for zaznam in mereni:
    soucetTeplot += zaznam.teplota
    soucetSrazek += zaznam.srazky
print(f"Průměr: {soucetTeplot/len(mereni):.2f} °C")
print(f"Srážky: {soucetSrazek:.2f} mm")
