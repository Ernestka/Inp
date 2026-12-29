"""Défi 8. Le code de César

Pour coder un message, on décale chaque lettre de cle positions dans l'alphabet ; après z, on revient à a. Écrivez cesar(texte, cle) pour des lettres minuscules sans accent ; les autres caractères restent inchangés. Comment décoder un message avec la même fonction ?
"""

def cesar(texte, cle):
    """Décale chaque lettre minuscule de cle positions."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert cesar("bonjour xyz !", 3) == "erqmrxu abc !"
assert cesar(cesar("python", 7), -7) == "python"
print("Bravo, toutes les vérifications passent.")
