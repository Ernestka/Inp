"""Exercice 9.4. Ajouter au journal

Écrivez noter(nom_fichier, message), qui ajoute un message à la fin du fichier sans effacer les précédents.
"""

def preparer(nom, contenu):
    """Crée un fichier de test (fourni : ne pas modifier)."""
    with open(nom, "w", encoding="utf-8") as f:
        f.write(contenu)


def noter(nom_fichier, message):
    """Ajoute une ligne à la fin du fichier."""
    # TODO : remplacez pass par votre code
    pass


# --- Vérification automatique : ne pas modifier ---
preparer("test_journal.txt", "")
noter("test_journal.txt", "ouverture")
noter("test_journal.txt", "fermeture")
with open("test_journal.txt", encoding="utf-8") as f:
    assert f.read() == "ouverture\nfermeture\n"
print("Bravo, toutes les vérifications passent.")
