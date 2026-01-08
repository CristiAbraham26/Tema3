def afiseaza(tabla):
    for linie in tabla:
        print(" ".join(linie))
    print()

def citeste_mutare(tabla, jucator):
    while True:
        intrare = input(f"Jucător {jucator}, alege o poziție (1-9): ").strip()
        if intrare not in "123456789" or len(intrare) != 1:
            print("Eroare: Introdu o cifră de la 1 la 9!")
            continue
        pozitie = int(intrare) - 1
        linie = pozitie // 3
        coloana = pozitie % 3
        if tabla[linie][coloana] == ".":
            return linie, coloana
        else:
            print(f"Poziția {intrare} este deja ocupată! Alege alta.")


def stare_joc(tabla):
    for i in range(3):
        if tabla[i][0] == tabla[i][1] == tabla[i][2] != ".":
            return tabla[i][0]
        if tabla[0][i] == tabla[1][i] == tabla[2][i] != ".":
            return tabla[0][i]
    if tabla[0][0] == tabla[1][1] == tabla[2][2] != ".":
        return tabla[0][0]
    if tabla[0][2] == tabla[1][1] == tabla[2][0] != ".":
        return tabla[0][2]
    for linie in tabla:
        if "." in linie:
            return "CONTINUA"
    return "EGAL"


if __name__ == '__main__':
    tabla = []
    for i in range(3):
        rand = [".", ".", "."]
        tabla.append(rand)
    jucator_curent = "X"
    print("START JOC X și 0")
    while True:
        afiseaza(tabla)
        linie,coloana= citeste_mutare(tabla, jucator_curent)
        tabla[linie][coloana] = jucator_curent
        stare = stare_joc(tabla)
        if stare != "CONTINUA":
            afiseaza(tabla)
            if stare == "EGAL":
                print("Remiză!")
            else:
                print(f"Jucătorul {stare} a câștigat!")
            break
        if jucator_curent == "X":
            jucator_curent = "O"
        else:
            jucator_curent = "X"