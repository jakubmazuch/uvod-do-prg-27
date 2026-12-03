from datetime import date, datetime

zdroj = "jmena.csv"
cil = "jmena-vek-18.csv"
dnes = date.today()

try:
    with open(zdroj, mode="r", encoding="utf-8") as vstup:
        with open(cil, mode="w", encoding="utf-8") as vystup:
            for radek in vstup:
                cele_jmeno, datum_narozeni = radek.strip().split(";")
                narozeni = datetime.strptime(datum_narozeni, "%d.%m.%Y").date()

                if narozeni > dnes:
                    continue

                vek = dnes.year - narozeni.year
                if (dnes.month, dnes.day) < (narozeni.month, narozeni.day):
                    vek += -1
                if vek < 18:
                    vystup.write(f"{cele_jmeno},{vek}\n")

except FileNotFoundError:
    print("Vstupní soubor nebyl nalezen.")
except ValueError:
    print("Neočekávaný formát data narození.")
else:
    print("Hotovo.")
