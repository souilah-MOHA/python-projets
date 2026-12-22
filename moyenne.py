"""Calcul d'une moyenne avec coefficients."""


def moyenne(notes):
    """notes : liste de couples (note, coefficient)."""
    total_coef = sum(c for _, c in notes)
    if total_coef == 0:
        raise ValueError("aucune note")
    return sum(n * c for n, c in notes) / total_coef


if __name__ == "__main__":
    notes = []
    print("Entrez : note coefficient (ligne vide pour terminer)")
    while True:
        ligne = input("> ").strip()
        if not ligne:
            break
        try:
            note, coef = map(float, ligne.split())
        except ValueError:
            print("Exemple : 14.5 3")
            continue
        if not 0 <= note <= 20 or coef <= 0:
            print("Note entre 0 et 20, coefficient positif.")
            continue
        notes.append((note, coef))
    if notes:
        print(f"Moyenne : {moyenne(notes):.2f} / 20")
