"""Jeu : deviner un nombre entre 1 et 100."""
import random


def comparer(essai, secret):
    if essai < secret:
        return "Plus grand"
    if essai > secret:
        return "Plus petit"
    return "Gagné"


if __name__ == "__main__":
    secret = random.randint(1, 100)
    essais = 0
    while True:
        try:
            essai = int(input("Votre nombre (1-100) : "))
        except ValueError:
            print("Entrez un nombre entier.")
            continue
        essais += 1
        reponse = comparer(essai, secret)
        print(reponse)
        if reponse == "Gagné":
            print("Nombre d'essais :", essais)
            break
