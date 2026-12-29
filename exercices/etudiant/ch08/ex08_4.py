"""Exercice 8.4. Extension d'un fichier

Écrivez extension(nom), qui renvoie l'extension en minuscules, sans le point, ou une chaîne vide s'il n'y en a pas.
"""

def extension(nom):
    """Renvoie l'extension d'un nom de fichier."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert extension("devoir.PY") == "py"
assert extension("notes.2026.csv") == "csv"
assert extension("README") == ""
print("Bravo, toutes les vérifications passent.")
