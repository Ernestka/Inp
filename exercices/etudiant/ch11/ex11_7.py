"""Exercice 11.7. PGCD

L'algorithme d'Euclide calcule le plus grand commun diviseur : tant que b n'est pas nul, remplacer (a, b) par (b, a % b). Le résultat est a. Écrivez pgcd(a, b).
"""

def pgcd(a, b):
    """Renvoie le plus grand commun diviseur (algorithme d'Euclide)."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert pgcd(48, 36) == 12
assert pgcd(7, 5) == 1
assert pgcd(10, 0) == 10
print("Bravo, toutes les vérifications passent.")
