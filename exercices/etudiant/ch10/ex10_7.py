"""Exercice 10.7. Trouver l'erreur de logique

Aucun message ne s'affiche, mais le résultat est faux pour certaines listes. Trouvez une liste qui le montre, puis corrigez.


def minimum(valeurs):
    petit = 0
    for v in valeurs:
        if v < petit:
            petit = v
    return petit

"""

def minimum(valeurs):
    """Renvoie la plus petite valeur d'une liste non vide."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert minimum([5, 3, 8]) == 3
assert minimum([-1, -7]) == -7
assert minimum([4]) == 4
print("Bravo, toutes les vérifications passent.")
