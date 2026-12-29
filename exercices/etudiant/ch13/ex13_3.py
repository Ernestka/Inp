"""Exercice 13.3. Bibliothèque : recherche par titre

Écrivez rechercher(livres, mot), qui renvoie la liste des titres contenant le mot, sans tenir compte des majuscules.
"""

def rechercher(livres, mot):
    """Renvoie les titres qui contiennent mot."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
livres = [{"titre": "Initiation à Python"}, {"titre": "Algèbre"}, {"titre": "Python et données"}]
assert rechercher(livres, "PYTHON") == ["Initiation à Python", "Python et données"]
assert rechercher(livres, "chimie") == []
print("Bravo, toutes les vérifications passent.")
