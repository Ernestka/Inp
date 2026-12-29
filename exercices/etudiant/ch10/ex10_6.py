"""Exercice 10.6. Un try trop large

Cette fonction renvoie toujours "Fichier absent", même quand le fichier existe. Trouvez les deux problèmes et corrigez-les.


def premiere_ligne(nom):
    try:
        with open(nom, encoding="utf-8") as f:
            return f.readlines()[0].stripp()
    except:
        return "Fichier absent"

"""

def premiere_ligne(nom):
    """Renvoie la première ligne d'un fichier non vide."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
with open("test_ligne.txt", "w", encoding="utf-8") as f:
    f.write("Bonjour\nBukavu\n")
assert premiere_ligne("test_ligne.txt") == "Bonjour"
assert premiere_ligne("fichier_inconnu.txt") == "Fichier absent"
print("Bravo, toutes les vérifications passent.")
