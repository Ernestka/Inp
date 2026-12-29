"""Exercice 10.5. Somme tolérante

Écrivez somme_valide(textes), qui reçoit une liste de textes et renvoie le tuple (somme des nombres valides, liste des textes rejetés).
"""

def somme_valide(textes):
    """Additionne les nombres et rassemble les textes invalides."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert somme_valide(["10", "abc", "2.5", ""]) == (12.5, ["abc", ""])
assert somme_valide([]) == (0, [])
print("Bravo, toutes les vérifications passent.")
