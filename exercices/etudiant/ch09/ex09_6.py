"""Exercice 9.6. Moyennes depuis un CSV

Le fichier a les colonnes nom, note1 et note2. Écrivez moyennes(nom_fichier), qui renvoie un dictionnaire nom → moyenne.
"""

def preparer(nom, contenu):
    """Crée un fichier de test (fourni : ne pas modifier)."""
    with open(nom, "w", encoding="utf-8") as f:
        f.write(contenu)


import csv


def moyennes(nom_fichier):
    """Renvoie un dictionnaire nom -> moyenne."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
preparer("test_notes.csv", "nom,note1,note2\nAmina,14,16\nBaraka,9,12\n")
assert moyennes("test_notes.csv") == {"Amina": 15.0, "Baraka": 10.5}
print("Bravo, toutes les vérifications passent.")
