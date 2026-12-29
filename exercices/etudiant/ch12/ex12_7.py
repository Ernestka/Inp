"""Exercice 12.7. Premier doublon

Écrivez premier_doublon(liste), qui renvoie le premier élément déjà rencontré, ou None. Votre solution doit être en O(n).
"""

def premier_doublon(liste):
    """Renvoie le premier élément qui se répète, ou None."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert premier_doublon(["E1", "E2", "E1", "E2"]) == "E1"
assert premier_doublon([3, 5, 5, 3]) == 5
assert premier_doublon([1, 2, 3]) is None
assert premier_doublon(list(range(20000))) is None
print("Bravo, toutes les vérifications passent.")
