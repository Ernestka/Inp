"""Exercice 11.6. Le deuxième meilleur

Écrivez deuxieme(valeurs), qui renvoie la deuxième plus grande valeur distincte, ou None si elle n'existe pas. Ne triez pas la liste.
"""

def deuxieme(valeurs):
    """Renvoie la deuxième plus grande valeur distincte, ou None."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert deuxieme([12, 17, 15]) == 15
assert deuxieme([17, 17, 9]) == 9
assert deuxieme([5, 5]) is None
assert deuxieme([9, 12]) == 9
print("Bravo, toutes les vérifications passent.")
