"""Défi 11. Fusionner deux listes triées

Deux bureaux ont chacun une liste de noms déjà triée. Écrivez fusion(a, b), qui renvoie une seule liste triée en avançant dans les deux listes à la fois, sans utiliser sorted() ni sort().
"""

def fusion(a, b):
    """Fusionne deux listes triées en une seule liste triée."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert fusion(["Amina", "Neema"], ["Bahati", "Zawadi"]) == ["Amina", "Bahati", "Neema", "Zawadi"]
assert fusion([], [1, 2]) == [1, 2]
assert fusion([1, 4, 9], [2]) == [1, 2, 4, 9]
print("Bravo, toutes les vérifications passent.")
