"""Exercice 12.4. Réparer grâce aux tests

Cette fonction doit renvoyer la moyenne des notes valides (entre 0 et 20) et None s'il n'y en a aucune. Trouvez les cas qui échouent et corrigez-la.


def moyenne_valide(notes):
    total = 0
    for n in notes:
        if 0 < n < 20:
            total += n
    return total / len(notes)

"""

def moyenne_valide(notes):
    """Moyenne des notes comprises entre 0 et 20 inclus, ou None."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert moyenne_valide([10, 14]) == 12
assert moyenne_valide([20, 0]) == 10
assert moyenne_valide([12, 99]) == 12
assert moyenne_valide([]) is None
assert moyenne_valide([-1]) is None
print("Bravo, toutes les vérifications passent.")
