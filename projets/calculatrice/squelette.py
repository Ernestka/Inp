"""Projet : calculatrice scientifique. Fichier à compléter."""


def calculer(a, operation, b):
    """Renvoie le résultat de l'opération (+, -, *, /, **, %).

    "%" signifie ici « pourcentage » : 20 % 150 donne 30.
    Lève ValueError si l'opération est impossible ou inconnue.
    """
    # TODO


def analyser(texte):
    """Transforme "12 * 4" en (12.0, "*", 4.0).

    Lève ValueError si le texte est incomplet ou contient un nombre incorrect.
    """
    # TODO


def tester():
    assert calculer(12, "*", 4) == 48
    assert calculer(20, "%", 150) == 30
    assert analyser("12 * 4") == (12.0, "*", 4.0)
    print("Tests de base réussis.")


def menu():
    """Affiche le menu et appelle les fonctions ci-dessus."""
    # TODO : à écrire en dernier


if __name__ == "__main__":
    # Retirez le # devant tester() dès que vous avez écrit les fonctions.
    # tester()
    menu()
