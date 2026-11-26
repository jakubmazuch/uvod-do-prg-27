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


def fibonacci(n):
    cleny = []

    def pridej_cleny(zbyva, aktualni, nasledujici):
        if zbyva == 0:
            return

        cleny.append(aktualni)
        pridej_cleny(zbyva-1, nasledujici, aktualni+nasledujici)

    pridej_cleny(n, 0, 1)
    return cleny


vstup = nacti()
cleny = fibonacci(vstup)

print(f"Prvních {vstup} členů Fibonacciho posloupnosti: {cleny}")
print(f"{vstup}. člen Fibonacciho posloupnosti: {cleny[-1]}")
