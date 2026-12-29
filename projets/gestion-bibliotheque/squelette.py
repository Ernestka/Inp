"""Projet : gestion d'une bibliothèque. Fichier à compléter."""

MAX_PRETS = 2


def ajouter(livres, code, titre, auteur):
    """Ajoute un livre au dictionnaire livres (code -> dictionnaire).

    Lève ValueError si le code existe déjà.
    """
    # TODO


def rechercher(livres, mot):
    """Renvoie la liste des codes dont le titre ou l'auteur contient mot."""
    # TODO


def preter(livres, code, personne):
    """Enregistre un prêt. Lève ValueError si une règle n'est pas respectée."""
    # TODO


def rendre(livres, code):
    """Rend le livre disponible. Lève ValueError s'il n'était pas prêté."""
    # TODO


def tester():
    livres = {}
    ajouter(livres, "L1", "Initiation à Python", "K. Mugisho")
    assert rechercher(livres, "PYTHON") == ["L1"]
    preter(livres, "L1", "Neema")
    assert livres["L1"]["emprunteur"] == "Neema"
    rendre(livres, "L1")
    assert livres["L1"]["emprunteur"] is None
    print("Tests de base réussis.")


def menu():
    """Affiche le menu et appelle les fonctions ci-dessus."""
    # TODO : à écrire en dernier


if __name__ == "__main__":
    # Retirez le # devant tester() dès que vous avez écrit les fonctions.
    # tester()
    menu()
