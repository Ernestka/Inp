"""Défi 13. Gérer un carnet de dettes

Réalisez l'application décrite dans la page de conception du chapitre 14. Commencez par ajouter_dette, payer et total, dont les tests sont fournis. Ajoutez ensuite l'enregistrement dans un fichier et un menu.
"""

def ajouter_dette(dettes, nom, montant):
    """Augmente la dette d'un client."""
    # TODO : remplacez pass par votre code
    pass


def payer(dettes, nom, montant):
    """Enregistre un paiement ; supprime le client dont la dette est nulle."""
    # TODO : remplacez pass par votre code
    pass


def total(dettes):
    """Renvoie la somme des dettes."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
d = {}
ajouter_dette(d, "Amina", 5000)
ajouter_dette(d, "Amina", 1000)
ajouter_dette(d, "Baraka", 2000)
assert total(d) == 8000
payer(d, "Amina", 6000)
assert d == {"Baraka": 2000}
try:
    payer(d, "Baraka", 3000)
    assert False, "une ValueError était attendue"
except ValueError:
    assert d == {"Baraka": 2000}
print("Bravo, toutes les vérifications passent.")
