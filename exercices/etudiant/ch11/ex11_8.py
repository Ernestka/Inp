"""Exercice 11.8. Tri à bulles

Le tri à bulles compare chaque élément à son voisin de droite et les échange s'ils sont dans le mauvais ordre ; on recommence jusqu'à ce qu'aucun échange ne soit nécessaire. Écrivez tri_bulles(liste), qui renvoie une nouvelle liste.
"""

def tri_bulles(liste):
    """Renvoie une copie triée par ordre croissant."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
depart = [29, 10, 14, 5]
assert tri_bulles(depart) == [5, 10, 14, 29]
assert depart == [29, 10, 14, 5]
assert tri_bulles([]) == []
assert tri_bulles([2, 2, 1]) == [1, 2, 2]
print("Bravo, toutes les vérifications passent.")
