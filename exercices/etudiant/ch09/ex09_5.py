"""Exercice 9.5. Lire sans planter

Écrivez lire(nom_fichier), qui renvoie le contenu du fichier, ou None s'il n'existe pas.
"""

def preparer(nom, contenu):
    """Crée un fichier de test (fourni : ne pas modifier)."""
    with open(nom, "w", encoding="utf-8") as f:
        f.write(contenu)


def lire(nom_fichier):
    """Renvoie le contenu, ou None si le fichier est absent."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
preparer("test_lire.txt", "bonjour")
assert lire("test_lire.txt") == "bonjour"
assert lire("fichier_qui_n_existe_pas.txt") is None
print("Bravo, toutes les vérifications passent.")
