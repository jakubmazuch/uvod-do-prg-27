import unicodedata


def odstranDiakritiku(text):
    rozlozeny_text = unicodedata.normalize("NFD", text)
    vysledek = ""
    for znak in rozlozeny_text:
        if not unicodedata.combining(znak):
            vysledek += znak
    return vysledek


zdroj = "jmena.csv"
cil = "jmena-emaily.csv"

with open(zdroj, mode="r", encoding="utf-8") as vstup:
    with open(cil, mode="w", encoding="utf-8") as vystup:
        for radek in vstup:
            jmeno, datum = radek.strip().split(";")
            casti = jmeno.split()

            krestni_jmeno = odstranDiakritiku(casti[0].lower())
            prijmeni = odstranDiakritiku(casti[1].lower())

            email = f"{prijmeni}.{krestni_jmeno[0]}@skola.cz"
            vystup.write(email + "\n")
