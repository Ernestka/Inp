"""Exercice 8.8. Mot de passe robuste

Écrivez problemes(mot_de_passe), qui renvoie la liste des défauts parmi "trop court" (moins de 8 caractères), "sans chiffre", "sans majuscule". Une liste vide signifie que tout va bien.
"""

def problemes(mot_de_passe):
    """Renvoie la liste des défauts d'un mot de passe."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert problemes("LacKivu2026") == []
assert problemes("abc") == ["trop court", "sans chiffre", "sans majuscule"]
assert problemes("motdepasse1") == ["sans majuscule"]
print("Bravo, toutes les vérifications passent.")
