cesta = 'jmena.csv'

with open(cesta, mode="r", encoding="utf-8") as soubor:
    radky = soubor.readlines()
    print(radky[0])
