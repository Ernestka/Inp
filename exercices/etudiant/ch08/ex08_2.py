"""Exercice 8.2. Oui ou non

Écrivez est_oui(reponse), qui renvoie True pour oui, o, OUI,  Oui , etc.
"""

def est_oui(reponse):
    """Interprète une réponse libre comme un oui."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
assert est_oui(" OUI ")
assert est_oui("o")
assert not est_oui("non")
assert not est_oui("")
print("Bravo, toutes les vérifications passent.")
