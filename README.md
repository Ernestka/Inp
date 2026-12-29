# Introduction à la programmation avec Python

Site de cours complet, en français, pour les étudiants de **Bac 0 Informatique** de l'**Université Catholique de Bukavu** (UCB), République démocratique du Congo.

**Site :** <https://ernestka.github.io/intro-programmation-python-ucb/>

## Contenu

| Élément | Quantité |
|:--|--:|
| Chapitres | 15 (0 à 14) |
| Exercices à résoudre et défis | 134 |
| Fichiers de départ Python | 114 |
| Notebooks Jupyter | 8 |
| Projets | 6 |
| Quiz courts, travaux pratiques, défis notés | 4, 4 et 6 |
| Examen blanc | 1 |

Les corrigés ne sont **pas** dans ce dépôt public : voir [`exercices/solutions-enseignant/README.md`](exercices/solutions-enseignant/README.md).

## Structure

```text
_quarto.yml          configuration et navigation du site
index.qmd            accueil
syllabus.qmd, schedule.qmd, evaluation.qmd, installation.qmd
guide/               objectifs, méthodes, soumission, conseils, aide
cours/               les 15 chapitres
cours/_exercices/    énoncés inclus dans les chapitres
exercices/etudiant/  un fichier .py par exercice
evaluations/         quiz, travaux pratiques, défis, examen blanc
notebooks/           notebooks .ipynb
projets/             énoncés, squelettes et données
ressources/          bonnes pratiques, glossaire, références
styles/, assets/     thème clair et sombre, polices, icônes
_outils/             simulation des saisies, archives, vérifications
.github/workflows/   construction et publication automatiques
```

## Publier sur GitHub Pages

1. Créez sur GitHub un dépôt **public** et vide nommé `intro-programmation-python-ucb`.
2. Envoyez-y ce dossier :

   ```bash
   git remote add origin https://github.com/Ernestka/intro-programmation-python-ucb.git
   git push -u origin main
   ```

3. Dans *Settings → Pages*, choisissez **Source : GitHub Actions**.
4. Dans l'onglet *Actions*, relancez « Construire et publier le site » si la première exécution a échoué avant l'étape 3.

Ensuite, chaque modification envoyée sur `main` met le site à jour. La publication est annulée si une vérification échoue.

**Autre nom de dépôt ou de compte ?** Remplacez `Ernestka/intro-programmation-python-ucb` et `ernestka.github.io` dans `_quarto.yml`, `README.md`, `notebooks/`, et relancez la publication.

## Travailler sur son ordinateur (facultatif)

Installez [Quarto](https://quarto.org/docs/get-started/) et Python 3.10 ou plus récent, puis :

```bash
pip install -r requirements.txt
quarto preview                        # aperçu qui se met à jour
quarto render                         # construction dans _site/
python _outils/verifier.py --site     # code, notebooks et liens
```

## Modifier le cours

- **Un chapitre :** modifiez le fichier `.qmd`. Les blocs ```` ```{python} ```` sont exécutés pendant la construction ; les sorties affichées sont donc toujours exactes.
- **Un programme avec `input()` :** préparez les réponses dans un bloc caché avec `simuler("réponse 1", "réponse 2")`, défini dans `_outils/simulateur.py`.
- **Un questionnaire :** bloc `::: {.quiz}`, bonne réponse notée `- [x]`, explication après `>`.
- **Un exercice :** l'énoncé est dans `cours/_exercices/`, le fichier de départ dans `exercices/etudiant/`. L'enseignant qui possède l'archive des corrigés modifie plutôt `sources/chXX.py`, puis lance `generer.py` : énoncé, fichier et corrigé restent cohérents.

## Avertissements

Les modalités d'évaluation et le calendrier sont des propositions de l'enseignant, pas des règlements officiels de l'UCB. Les tarifs, taux de change, relevés et noms de personnes sont fictifs.

## Licence

Textes, exercices et notebooks : [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr). Code : MIT. Voir [`LICENSE`](LICENSE).

Auteur : Ernest Katembo Muhasa. L'organisation du site s'inspire du cours [Introduction to Machine Learning](https://clairedavid.online/intro_to_ml/intro.html) de Claire David ; le contenu est original.
