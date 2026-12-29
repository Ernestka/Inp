"""Exercice 10.4. Âge raisonnable

Écrivez verifier_age(age), qui renvoie l'âge s'il est compris entre 0 et 120 et lève sinon une ValueError avec un message en français.
"""

def verifier_age(age):
    """Renvoie l'âge s'il est plausible, sinon lève ValueError."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert verifier_age(19) == 19
try:
    verifier_age(-3)
    assert False, "une ValueError était attendue"
except ValueError:
    pass
print("Bravo, toutes les vérifications passent.")
