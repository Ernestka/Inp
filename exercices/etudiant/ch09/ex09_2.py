"""Exercice 9.2. Compter les lignes

Écrivez compter_lignes(nom_fichier), qui renvoie le nombre de lignes non vides.
"""

def preparer(nom, contenu):
    """Crée un fichier de test (fourni : ne pas modifier)."""
    with open(nom, "w", encoding="utf-8") as f:
        f.write(contenu)


def compter_lignes(nom_fichier):
    """Compte les lignes non vides."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
preparer("test_lignes.txt", "a\n\nb\n   \nc\n")
assert compter_lignes("test_lignes.txt") == 3
print("Bravo, toutes les vérifications passent.")
