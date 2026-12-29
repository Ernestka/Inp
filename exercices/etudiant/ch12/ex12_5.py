"""Exercice 12.5. Compter les comparaisons

Écrivez recherche_comptee(liste, cible), qui renvoie un tuple (indice ou -1, nombre de comparaisons). Testez le meilleur cas et le pire cas sur 1 000 éléments.
"""

def recherche_comptee(liste, cible):
    """Recherche linéaire qui compte ses comparaisons."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
grande = list(range(1000))
assert recherche_comptee(grande, 0) == (0, 1)
assert recherche_comptee(grande, 999) == (999, 1000)
assert recherche_comptee(grande, -5) == (-1, 1000)
print("Bravo, toutes les vérifications passent.")
