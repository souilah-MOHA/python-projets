"""Loi d'Ohm : U = R x I"""


def tension(r, i):
    return r * i


def courant(u, r):
    return u / r


def resistance(u, i):
    return u / i


if __name__ == "__main__":
    print("1 : calculer U   2 : calculer I   3 : calculer R")
    choix = input("Choix : ").strip()
    try:
        if choix == "1":
            print("U =", tension(float(input("R (ohm) : ")), float(input("I (A) : "))), "V")
        elif choix == "2":
            print("I =", courant(float(input("U (V) : ")), float(input("R (ohm) : "))), "A")
        elif choix == "3":
            print("R =", resistance(float(input("U (V) : ")), float(input("I (A) : "))), "ohm")
        else:
            print("Choix inconnu.")
    except (ValueError, ZeroDivisionError):
        print("Valeur non valide.")
