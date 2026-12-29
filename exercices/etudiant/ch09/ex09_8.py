"""Exercice 9.8. Stock dans un CSV

Écrivez enregistrer_stock(nom_fichier, stock) et charger_stock(nom_fichier). Le stock est un dictionnaire produit → quantité. Recharger un stock enregistré doit redonner exactement le même dictionnaire ; un fichier absent donne un dictionnaire vide.
"""

import csv


def enregistrer_stock(nom_fichier, stock):
    """Écrit le stock dans un fichier CSV."""
    # TODO : remplacez pass par votre code
    pass


def charger_stock(nom_fichier):
    """Relit un stock ; renvoie {} si le fichier est absent."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
s = {"riz": 10, "huile, 1 L": 4}
enregistrer_stock("test_stock.csv", s)
assert charger_stock("test_stock.csv") == s
assert charger_stock("aucun_stock.csv") == {}
print("Bravo, toutes les vérifications passent.")
