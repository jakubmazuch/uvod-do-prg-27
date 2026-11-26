while True:
    text = input("Zadej celé číslo: ")

    try:
        cislo = int(text)
    except ValueError:
        print("Zadejte celé kladné číslo.")
        continue

    break


print(f"Číslo zvětšené o jedničku: {cislo+1}")
