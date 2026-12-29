"""Outils utilisés pendant la construction du site.

Les pages sont exécutées sans clavier : `simuler` prépare les réponses que
l'utilisateur aurait tapées, puis `input` les affiche comme dans un terminal.
"""
import os
import subprocess
import sys
import tempfile

_reponses = []


def simuler(*valeurs):
    """Prépare les prochaines saisies."""
    _reponses[:] = [str(v) for v in valeurs]


def input(message=""):
    if not _reponses:
        raise EOFError("Aucune saisie simulée : appelez simuler(...) avant.")
    valeur = _reponses.pop(0)
    print(f"{message}{valeur}")
    return valeur


def montrer_erreur(code):
    """Exécute un script fautif et affiche le message tel que le terminal le montre."""
    with tempfile.TemporaryDirectory() as d:
        chemin = os.path.join(d, "programme.py")
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(code)
        r = subprocess.run([sys.executable, "programme.py"], cwd=d, capture_output=True, text=True)
    print(r.stderr.replace(d + os.sep, "").strip())


def dossier_temporaire():
    """Travaille dans un dossier vide pour ne pas créer de fichiers dans le dépôt."""
    os.chdir(tempfile.mkdtemp())


try:
    get_ipython().run_line_magic("xmode", "Minimal")
except NameError:
    pass
