"""Exercice 12.8. Problème complet : la salle d'examen

Des étudiants arrivent et repartent. mouvements est une liste de +1 (entrée) et -1 (sortie). Appliquez les six étapes de la méthode, puis écrivez affluence_maximale(mouvements), qui renvoie le plus grand nombre de personnes présentes en même temps. La salle est vide au départ.
"""

def affluence_maximale(mouvements):
    """Renvoie le nombre maximal de personnes présentes en même temps."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert affluence_maximale([1, 1, -1, 1, 1, -1]) == 3
assert affluence_maximale([]) == 0
assert affluence_maximale([1, -1, 1, -1]) == 1
print("Bravo, toutes les vérifications passent.")
