"""Défi 7. Mini-relevé bancaire

Un compte est représenté par la liste de ses opérations : positives pour un dépôt, négatives pour un retrait. Écrivez solde(operations), retrait_possible(operations, montant) et resume(operations), qui renvoie le tuple (total des dépôts, total des retraits, solde). Le total des retraits est un nombre positif.
"""

def solde(operations):
    """Renvoie le solde du compte."""
    # TODO : remplacez pass par votre code
    pass


def retrait_possible(operations, montant):
    """Dit si l'on peut retirer ce montant, strictement positif."""
    # TODO : remplacez pass par votre code
    pass


def resume(operations):
    """Renvoie (total des dépôts, total des retraits, solde)."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
compte = [50000, -12000, 8000, -6000]
assert solde(compte) == 40000
assert retrait_possible(compte, 40000)
assert not retrait_possible(compte, 40001)
assert not retrait_possible(compte, -5)
assert resume(compte) == (58000, 18000, 40000)
assert resume([]) == (0, 0, 0)
print("Bravo, toutes les vérifications passent.")
