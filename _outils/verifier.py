"""Contrôles automatiques du dépôt.

  python _outils/verifier.py          vérifie notebooks, fichiers Python et exercices
  python _outils/verifier.py --site   vérifie en plus les liens internes du site construit
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import nbformat
from nbclient import NotebookClient

RACINE = Path(__file__).resolve().parent.parent
ENS = RACINE / "exercices" / "solutions-enseignant"
erreurs = []

SAISIE = '''def input(message=""):
    print(message + "12")
    return "12"
'''


def notebooks():
    import tempfile
    fichiers = sorted((RACINE / "notebooks").glob("*.ipynb")) + sorted((ENS / "notebooks").glob("*.ipynb"))
    for f in fichiers:
        nb = nbformat.read(f, as_version=4)
        nbformat.validate(nb)
        nb.cells.insert(0, nbformat.v4.new_code_cell(SAISIE))
        with tempfile.TemporaryDirectory() as d:
            try:
                NotebookClient(nb, timeout=60, kernel_name="python3", resources={"metadata": {"path": d}}).execute()
            except Exception as e:
                erreurs.append(f"{f.name} : {str(e)[-400:]}")
    print(len(fichiers), "notebooks validés et exécutés")


def fichiers_python():
    n = 0
    for f in RACINE.rglob("*.py"):
        if "_site" in f.parts or ".quarto" in f.parts:
            continue
        try:
            compile(f.read_text(encoding="utf-8"), str(f), "exec")
            n += 1
        except SyntaxError as e:
            erreurs.append(f"{f} : {e}")
    print(n, "fichiers Python sans erreur de syntaxe")


def blocs_markdown():
    """Compile les blocs ```python non exécutés (hors exemples volontairement fautifs)."""
    n = 0
    for f in RACINE.rglob("*.qmd"):
        if "_site" in f.parts:
            continue
        for m in re.finditer(r"^```python\n(.*?)^```", f.read_text(encoding="utf-8"), re.S | re.M):
            try:
                compile(m.group(1), f.name, "exec")
                n += 1
            except SyntaxError as e:
                print(f"  bloc fautif (à confirmer) : {f.name}, « {m.group(1).splitlines()[0][:50]} » : {e.msg}")
    print(n, "blocs de code non exécutés compilés")


class Liens(HTMLParser):
    def __init__(self):
        super().__init__()
        self.liens, self.ids, self.sans_alt = [], set(), 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        for cle in ("href", "src"):
            if a.get(cle):
                self.liens.append(a[cle])
        if tag == "img" and "alt" not in a:
            self.sans_alt += 1


def site():
    base = RACINE / "_site"
    pages = {}
    for p in base.rglob("*.html"):
        if "site_libs" in p.parts:
            continue
        x = Liens()
        x.feed(p.read_text(encoding="utf-8"))
        pages[p.resolve()] = x
    n = 0
    for p, x in pages.items():
        if x.sans_alt:
            erreurs.append(f"{p.name} : {x.sans_alt} image(s) sans texte alternatif")
        for lien in x.liens:
            u = urlsplit(lien)
            if u.scheme or u.netloc or lien.startswith(("data:", "javascript:")):
                continue
            n += 1
            cible = (p.parent / unquote(u.path)).resolve() if u.path else p
            if cible.is_dir():
                cible = cible / "index.html"
            if not cible.exists():
                erreurs.append(f"{p.relative_to(base)} -> {lien} : introuvable")
            elif u.fragment and cible in pages and unquote(u.fragment) not in pages[cible].ids:
                erreurs.append(f"{p.relative_to(base)} -> {lien} : ancre absente")
    print(len(pages), "pages,", n, "liens internes contrôlés")


if __name__ == "__main__":
    fichiers_python()
    blocs_markdown()
    notebooks()
    if "--site" in sys.argv:
        site()
    for e in erreurs:
        print("ERREUR", e)
    print("Résultat :", "échec" if erreurs else "tout est correct")
    sys.exit(bool(erreurs))
