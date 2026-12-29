"""Projet : analyse de la pluviométrie. Fichier à compléter."""


def charger(nom_fichier):
    """Renvoie (releves, rejets).

    releves : liste de tuples (date, mm) valides ; rejets : nombre de lignes écartées.
    Une hauteur est valide si c'est un nombre positif ou nul.
    """
    # TODO


def total_par_mois(releves):
    """Renvoie un dictionnaire "2026-01" -> total en mm."""
    # TODO


def mediane(valeurs):
    """Renvoie la médiane d'une liste non vide."""
    # TODO


def plus_longue_secheresse(releves):
    """Renvoie le plus grand nombre de relevés consécutifs égaux à 0."""
    # TODO


def tester():
    assert mediane([3, 1, 2]) == 2
    assert mediane([4, 1, 3, 2]) == 2.5
    assert plus_longue_secheresse([("a", 0), ("b", 0), ("c", 5), ("d", 0)]) == 2
    print("Tests de base réussis.")


def menu():
    """Affiche le menu et appelle les fonctions ci-dessus."""
    # TODO : à écrire en dernier


if __name__ == "__main__":
    # Retirez le # devant tester() dès que vous avez écrit les fonctions.
    # tester()
    menu()
