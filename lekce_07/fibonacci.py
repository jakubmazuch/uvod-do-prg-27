def nacti():
    while True:
        text = input("Zadej počet členů Fibonacciho posloupnosti: ")

        try:
            n = int(text)
        except ValueError:
            print("Zadejte celé kladné číslo.")
            continue

        if n <= 0:
            print("Počet členů musí být kladný.")
            continue

        return n


vstup = nacti()
cleny = []
aktualni = 0
nasledujici = 1

for _ in range(vstup):
    cleny.append(aktualni)

    dalsi = aktualni + nasledujici
    aktualni = nasledujici
    nasledujici = dalsi

print(f"Prvních {vstup} členů Fibonacciho posloupnosti: {cleny}")
print(f"{vstup}. člen Fibonacciho posloupnosti: {cleny[-1]}")
