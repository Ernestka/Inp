"""Exercice 13.5. Données : écart à la moyenne

Écrivez mois_au_dessus(donnees), qui reçoit un dictionnaire mois → hauteur de pluie et renvoie la liste des mois strictement au-dessus de la moyenne.
"""

def mois_au_dessus(donnees):
    """Renvoie les mois dont la valeur dépasse la moyenne."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert mois_au_dessus({"Jan": 140, "Fév": 150, "Mar": 10}) == ["Jan", "Fév"]
assert mois_au_dessus({"Jan": 5}) == []
print("Bravo, toutes les vérifications passent.")
