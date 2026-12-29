"""Exercice 13.1. Calculatrice : pourcentage

Écrivez pourcentage(partie, total), qui renvoie le pourcentage arrondi à une décimale et lève ValueError si le total est nul.
"""

def pourcentage(partie, total):
    """Renvoie la part en pourcentage, arrondie à une décimale."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert pourcentage(36, 48) == 75.0
assert pourcentage(1, 3) == 33.3
try:
    pourcentage(1, 0)
    assert False, "une ValueError était attendue"
except ValueError:
    pass
print("Bravo, toutes les vérifications passent.")
