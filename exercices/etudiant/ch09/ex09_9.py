"""Défi 9. Nettoyer un relevé

Un fichier de relevés contient une valeur par ligne, avec des lignes vides, du texte, des virgules décimales et des valeurs négatives. Écrivez nettoyer(source, destination) : elle écrit dans destination les valeurs correctes (une par ligne, avec un point décimal) et renvoie un tuple (nombre de valeurs gardées, nombre de lignes rejetées). Les lignes vides ne sont comptées ni dans l'un ni dans l'autre.
"""

def preparer(nom, contenu):
    """Crée un fichier de test (fourni : ne pas modifier)."""
    with open(nom, "w", encoding="utf-8") as f:
        f.write(contenu)


def nettoyer(source, destination):
    """Copie les valeurs valides de source vers destination."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
preparer("test_brut.txt", "12,5\n\npanne\n-4\n8\n0\n")
assert nettoyer("test_brut.txt", "test_propre.txt") == (3, 2)
with open("test_propre.txt", encoding="utf-8") as f:
    assert f.read() == "12.5\n8.0\n0.0\n"
print("Bravo, toutes les vérifications passent.")
