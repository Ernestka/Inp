"""Défi 10. Transfert entre comptes

comptes est un dictionnaire nom → solde. Écrivez transferer(comptes, source, destination, montant). Elle lève KeyError si un compte n'existe pas et ValueError si le montant est incorrect ou le solde insuffisant. Important : en cas d'erreur, aucun solde ne doit avoir changé. Écrivez vos propres tests pour le vérifier.
"""

def transferer(comptes, source, destination, montant):
    """Transfère un montant ; ne modifie rien si une règle est violée."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
c = {"Amina": 5000, "Baraka": 1000}
transferer(c, "Amina", "Baraka", 2000)
assert c == {"Amina": 3000, "Baraka": 3000}
for source, destination, montant, erreur in [
    ("Amina", "Zawadi", 100, KeyError),
    ("Amina", "Baraka", 9000, ValueError),
    ("Amina", "Baraka", -5, ValueError),
]:
    try:
        transferer(c, source, destination, montant)
        assert False, "une exception était attendue"
    except erreur:
        assert c == {"Amina": 3000, "Baraka": 3000}
print("Bravo, toutes les vérifications passent.")
