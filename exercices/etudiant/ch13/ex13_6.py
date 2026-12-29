"""Exercice 13.6. Commerce : valeur du stock

Écrivez valeur_stock(stock), où chaque produit est un dictionnaire avec les clés prix et quantite.
"""

def valeur_stock(stock):
    """Renvoie la valeur totale du stock au prix de vente."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert valeur_stock({"savon": {"prix": 800, "quantite": 10}, "sel": {"prix": 500, "quantite": 4}}) == 10000
assert valeur_stock({}) == 0
print("Bravo, toutes les vérifications passent.")
