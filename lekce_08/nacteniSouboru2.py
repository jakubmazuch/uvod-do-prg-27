cesta = 'jmena.csv'

with open(cesta, mode="r", encoding="utf-8") as soubor:
    for radek in soubor:
        cele_jmeno, datum_narozeni = radek.strip().split(";")
        print(f"Jméno: {cele_jmeno}, nar. {datum_narozeni}")
