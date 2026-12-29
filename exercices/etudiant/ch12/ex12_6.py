"""Exercice 12.6. Somme sans boucle

Écrivez somme_formule(n), qui calcule 1 + 2 + … + n en O(1), et comparez avec la version à boucle.
"""

def somme_formule(n):
    """Somme des entiers de 1 à n, en temps constant."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert somme_formule(1) == 1
assert somme_formule(100) == 5050
assert somme_formule(1000) == sum(range(1, 1001))
print("Bravo, toutes les vérifications passent.")
