"""Projet : suivi de la consommation électrique. Fichier à compléter."""

FRAIS_FIXES = 2000      # FC par mois (tarif fictif)
LIMITE = 100            # kWh au premier tarif
TARIF_1 = 100           # FC par kWh jusqu'à la limite
TARIF_2 = 180           # FC par kWh au-delà


def facture(kwh):
    """Renvoie le montant en FC, frais fixes compris."""
    # TODO


def consommations(releves):
    """releves : liste de tuples (mois, index), dans l'ordre du temps.

    Renvoie une liste de tuples (mois, kwh). Le premier relevé sert de départ
    et n'apparaît pas dans le résultat.
    """
    # TODO


def tester():
    assert facture(0) == 2000
    assert facture(100) == 12000
    assert facture(120) == 15600
    assert consommations([("déc", 1200), ("janv", 1290)]) == [("janv", 90)]
    print("Tests de base réussis.")


def menu():
    """Affiche le menu et appelle les fonctions ci-dessus."""
    # TODO : à écrire en dernier


if __name__ == "__main__":
    # Retirez le # devant tester() dès que vous avez écrit les fonctions.
    # tester()
    menu()
