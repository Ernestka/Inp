"""Exercice 13.2. Notes : taux de réussite

classe est un dictionnaire nom → liste de notes. Écrivez taux_reussite(classe), qui renvoie la proportion (entre 0 et 1) d'étudiants ayant au moins 10 de moyenne. Une classe vide donne 0.
"""

def taux_reussite(classe):
    """Proportion d'étudiants dont la moyenne atteint 10."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert taux_reussite({"A": [12, 8], "B": [5, 7]}) == 0.5
assert taux_reussite({}) == 0
print("Bravo, toutes les vérifications passent.")
