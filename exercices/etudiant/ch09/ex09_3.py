"""Exercice 9.3. Total des ventes

Un fichier contient un montant entier par ligne. Écrivez total_ventes(nom_fichier).
"""

def preparer(nom, contenu):
    """Crée un fichier de test (fourni : ne pas modifier)."""
    with open(nom, "w", encoding="utf-8") as f:
        f.write(contenu)


def total_ventes(nom_fichier):
    """Additionne les montants d'un fichier."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
preparer("test_ventes.txt", "12000\n8500\n4500\n")
assert total_ventes("test_ventes.txt") == 25000
print("Bravo, toutes les vérifications passent.")
