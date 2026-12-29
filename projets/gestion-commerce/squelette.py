"""Projet : gestion d'un petit commerce. Fichier à compléter."""

SEUIL = 5


def vendre(stock, ventes, produit, quantite):
    """Enregistre une vente.

    stock : dictionnaire produit -> {"prix_achat", "prix_vente", "quantite"}
    ventes : liste de tuples (produit, quantite), complétée par la fonction
    Renvoie le montant payé. Lève ValueError si la vente est impossible.
    """
    # TODO


def bilan(stock, ventes):
    """Renvoie (recette, cout, benefice)."""
    # TODO


def a_commander(stock, seuil=SEUIL):
    """Renvoie la liste des produits dont la quantité est inférieure ou égale au seuil."""
    # TODO


def tester():
    stock = {"savon": {"prix_achat": 600, "prix_vente": 800, "quantite": 10}}
    ventes = []
    assert vendre(stock, ventes, "savon", 6) == 4800
    assert stock["savon"]["quantite"] == 4
    assert bilan(stock, ventes) == (4800, 3600, 1200)
    assert a_commander(stock) == ["savon"]
    print("Tests de base réussis.")


def menu():
    """Affiche le menu et appelle les fonctions ci-dessus."""
    # TODO : à écrire en dernier


if __name__ == "__main__":
    # Retirez le # devant tester() dès que vous avez écrit les fonctions.
    # tester()
    menu()
