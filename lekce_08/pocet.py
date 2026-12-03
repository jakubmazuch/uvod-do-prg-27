pocet = 0
cesta = 'jena.csv'

try:
    with open(cesta, mode="r", encoding="utf-8") as soubor:
        for radek in soubor:
            pocet += 1
except FileNotFoundError:
    print(f"Soubor {cesta} se nepodařilo najít.")
except PermissionError:
    print(f"Nemáte oprávnění soubor {cesta} číst.")
else:
    print(f"Počet frekventantů: {pocet}")
