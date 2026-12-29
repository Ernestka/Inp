"""Exercice 7.4. Du print au return

Cette fonction affiche son résultat. Transformez-la pour qu'elle le renvoie, puis calculez la somme des factures pour 40 et 60 kWh.


def facture(kwh):
    print(2000 + 100 * kwh)

"""

def facture(kwh):
    """Renvoie le montant d'une facture (tarif fictif)."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert facture(0) == 2000
assert facture(40) + facture(60) == 14000
print("Bravo, toutes les vérifications passent.")
