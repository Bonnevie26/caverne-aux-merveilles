# La Caverne aux Merveilles — site de la boutique

Boutique associative de créateurs, 73 rue de la Liberté, 05200 Embrun.

- `site/` : le site prêt à publier (c'est ce dossier que Netlify met en ligne).
- `build.py` : génère `site/` (créateurs, ateliers, agenda du mois, bandeau saisonnier…). Lancer `python3 build.py` après chaque modification.
- `make_art.py` : dessine les cadres en arche et les lianes aquarellées.
- `site/_redirects` : redirige les anciennes adresses Webador vers les nouvelles pages.

Mise à jour courante : modifier l'agenda (`AGENDA`, `AFFICHE`) ou un créateur dans `build.py`, relancer `python3 build.py`, puis pousser sur GitHub — Netlify republie tout seul.
