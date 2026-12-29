"""Exercice 13.4. Bibliothèque : prêts en cours

Écrivez prets_par_personne(livres), qui renvoie un dictionnaire emprunteur → liste des codes. Les livres disponibles ont None comme emprunteur et ne figurent pas dans le résultat.
"""

def prets_par_personne(livres):
    """Regroupe les livres prêtés par emprunteur."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
livres = [
    {"code": "L1", "emprunteur": "Neema"},
    {"code": "L2", "emprunteur": None},
    {"code": "L3", "emprunteur": "Neema"},
    {"code": "L4", "emprunteur": "Bahati"},
]
assert prets_par_personne(livres) == {"Neema": ["L1", "L3"], "Bahati": ["L4"]}
print("Bravo, toutes les vérifications passent.")
