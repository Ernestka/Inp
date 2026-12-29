"""Exercice 10.2. Conversion sûre

Écrivez en_entier(texte, defaut=0), qui convertit un texte en entier et renvoie la valeur par défaut si c'est impossible.
"""

def en_entier(texte, defaut=0):
    """Convertit texte en entier, ou renvoie defaut."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert en_entier("25") == 25
assert en_entier("abc") == 0
assert en_entier("abc", -1) == -1
print("Bravo, toutes les vérifications passent.")
