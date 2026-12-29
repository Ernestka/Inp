"""Exercice 7.5. Mention

Écrivez mention(moyenne), qui renvoie "Échec" en dessous de 10, "Satisfaction" à partir de 10, "Distinction" à partir de 14 et "Grande distinction" à partir de 16.
"""

def mention(moyenne):
    """Renvoie la mention correspondant à une moyenne sur 20."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert mention(9.9) == "Échec"
assert mention(10) == "Satisfaction"
assert mention(14) == "Distinction"
assert mention(18) == "Grande distinction"
print("Bravo, toutes les vérifications passent.")
