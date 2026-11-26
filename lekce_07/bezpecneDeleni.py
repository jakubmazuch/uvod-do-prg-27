def bezpecne_deleni(delenec, delitel):
    try:
        delenec = float(delenec)
        delitel = float(delitel)
    except ValueError:
        print("Chyba 1")
        return None

    try:
        return delenec / delitel
    except ZeroDivisionError:
        print("Chyba 2")
        return None


a = input("Zadejte dělenec: ")
b = input("Zadejte dělitel: ")
vysl = bezpecne_deleni(a, b)

if vysl is not None:
    print(f"Výsledek: {vysl}")
