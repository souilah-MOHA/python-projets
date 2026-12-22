"""Calculatrice simple : + - * /"""


def calculer(a, operation, b):
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        if b == 0:
            raise ValueError("division par zéro impossible")
        return a / b
    raise ValueError("opération inconnue")


if __name__ == "__main__":
    try:
        a = float(input("Premier nombre : "))
        operation = input("Opération (+ - * /) : ").strip()
        b = float(input("Deuxième nombre : "))
        print("Résultat :", calculer(a, operation, b))
    except ValueError as erreur:
        print("Erreur :", erreur)
