"""Exercice 9.7. Rechercher dans un fichier

Écrivez chercher(nom_fichier, mot), qui renvoie la liste des numéros de lignes (à partir de 1) contenant le mot, sans tenir compte des majuscules.
"""

def preparer(nom, contenu):
    """Crée un fichier de test (fourni : ne pas modifier)."""
    with open(nom, "w", encoding="utf-8") as f:
        f.write(contenu)


def chercher(nom_fichier, mot):
    """Renvoie les numéros des lignes qui contiennent mot."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
preparer("test_texte.txt", "Python est simple\nJava aussi\nJ'aime python\n")
assert chercher("test_texte.txt", "PYTHON") == [1, 3]
assert chercher("test_texte.txt", "ruby") == []
print("Bravo, toutes les vérifications passent.")
