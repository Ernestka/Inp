"""Défi 12. Deux prix pour un budget

Écrivez deux_articles(prix, budget), qui renvoie deux prix de la liste (à deux positions différentes) dont la somme vaut exactement budget, sous forme de tuple croissant, ou None. Écrivez d'abord une solution en O(n²), puis cherchez une solution en O(n).
"""

def deux_articles(prix, budget):
    """Solution en O(n) : mémoriser les prix déjà vus."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert deux_articles([800, 3000, 1200, 500], 2000) == (800, 1200)
assert deux_articles([1000, 500], 2000) is None
assert deux_articles([1000, 1000], 2000) == (1000, 1000)
assert deux_articles([], 100) is None
print("Bravo, toutes les vérifications passent.")
