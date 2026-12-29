"""Exercice 13.8. Commerce : meilleure vente

ventes est une liste de tuples (produit, quantite). Écrivez plus_vendu(ventes), qui renvoie le produit dont la quantité totale est la plus grande, ou None si la liste est vide. En cas d'égalité, renvoyez le premier dans l'ordre alphabétique.
"""

def plus_vendu(ventes):
    """Renvoie le produit le plus vendu, ou None."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert plus_vendu([("sel", 4), ("riz", 3), ("riz", 3)]) == "riz"
assert plus_vendu([("sel", 4), ("riz", 4)]) == "riz"
assert plus_vendu([]) is None
print("Bravo, toutes les vérifications passent.")
