"""Prépare les archives .zip téléchargeables avant la construction du site."""
import zipfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE = RACINE / "assets" / "telechargements"
SORTIE.mkdir(parents=True, exist_ok=True)


def archiver(nom, dossier, extensions):
    cible = SORTIE / nom
    with zipfile.ZipFile(cible, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted((RACINE / dossier).rglob("*")):
            if f.suffix in extensions and "__pycache__" not in f.parts:
                z.write(f, f.relative_to(RACINE / dossier))


archiver("exercices-python.zip", "exercices/etudiant", {".py"})
archiver("notebooks-python.zip", "notebooks", {".ipynb"})
archiver("projets-python.zip", "projets", {".py", ".csv"})
