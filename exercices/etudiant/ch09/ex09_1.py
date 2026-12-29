"""Exercice 9.1. Écrire une liste

Écrivez ecrire_lignes(nom_fichier, lignes), qui écrit chaque texte de la liste sur sa propre ligne.
"""

def ecrire_lignes(nom_fichier, lignes):
    """Écrit une liste de textes, un par ligne."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
ecrire_lignes("test_villes.txt", ["Bukavu", "Goma"])
with open("test_villes.txt", encoding="utf-8") as f:
    assert f.read() == "Bukavu\nGoma\n"
print("Bravo, toutes les vérifications passent.")
