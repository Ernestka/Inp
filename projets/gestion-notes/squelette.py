"""Projet : gestion des notes. Fichier à compléter."""

COEFFICIENTS = {"algorithmique": 4, "python": 4, "anglais": 2}


def moyenne_ponderee(notes, coefficients=COEFFICIENTS):
    """notes : dictionnaire cours -> note. Renvoie la moyenne sur 20."""
    # TODO


def mention(moyenne):
    """Seuils d'exercice : 16 grande distinction, 14 distinction, 10 satisfaction."""
    # TODO


def classement(etudiants):
    """etudiants : dictionnaire nom -> notes.

    Renvoie une liste de tuples (rang, nom, moyenne). Deux étudiants
    ayant la même moyenne ont le même rang ; le rang suivant est sauté.
    """
    # TODO


def charger(nom_fichier):
    """Lit un CSV et renvoie le dictionnaire des étudiants."""
    # TODO


def tester():
    amina = {"algorithmique": 14, "python": 16, "anglais": 12}
    assert round(moyenne_ponderee(amina), 2) == 14.4
    assert mention(14) == "Distinction"
    assert mention(9.99) == "Échec"
    print("Tests de base réussis.")


def menu():
    """Affiche le menu et appelle les fonctions ci-dessus."""
    # TODO : à écrire en dernier


if __name__ == "__main__":
    # Retirez le # devant tester() dès que vous avez écrit les fonctions.
    # tester()
    menu()
