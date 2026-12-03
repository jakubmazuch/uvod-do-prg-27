barvy = ["červená", "zelena", "modrá"]

try:
    index = int(input("Zadej číslo: "))
    barva = barvy[index]
except IndexError:
    print("Chyba 1: Zadaná hodnota nemá přiřazenou barvu.")
except ValueError:
    print("Chyba 2: Zadaný vstup není povolen.")
else:
    print(f"Barva: {barva}")
