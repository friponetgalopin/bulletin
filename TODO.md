# TODO

Tailles (charge estimée, temps de travail effectif) :
**XS** < 1 h · **S** ≈ une demi-journée · **M** ≈ une journée · **L** 2 à 3 jours · **XL** plus de 3 jours (à découper).

Une ligne par tâche : `- [ ] [S] Verbe + objet — précision (origine : REVIEW 2026-12-11, raccourci, idée…)`.
Cocher quand c'est fait **et** en ligne. Dans chaque rubrique, du plus urgent au moins urgent.

## Bugs

## Prototype en cours (jusqu'au critère « Fini quand » de PITCH.md)

- [x] [S] Remplir PITCH.md
- [x] [XS] Renommer le dépôt en `bulletin` sur GitHub, puis initialiser le projet (STACK.md §17) — origine : pitch
- [x] [M] Revue de la littérature dans MODELE.md, sources lues et vérifiées — origine : pitch
- [x] [XS] Relever la grille de frais SwissBorg (échange, écart de prix) — origine : pitch
- [ ] [XS] Vérifier dans l'application SwissBorg le frais réel d'un échange et l'écart de prix (0,99 % annoncé) — origine : revue
- [x] [S] Charger l'historique journalier BTC et ETH depuis 2017 — origine : pitch
- [x] [M] Backtest des règles candidates (2017-2021 / 2022-2026, frais compris) — origine : pitch
- [x] [XS] Décider quoi afficher comme prévision : une valeur pariée, notée face à « rien ne bouge » — origine : Fripon
- [ ] [S] Choisir la règle qui fixe la valeur pariée, à partir de MODELE.md, puis la geler (v1 gelée le 16 décembre, pas encore en ligne) — origine : Fripon
- [ ] [S] Choisir le barème de note et écrire `app/note.py` (fait le 16 décembre, pas encore en ligne) — origine : BRIEF-REGLE
- [ ] [S] Choisir la règle de consigne et écrire `regle.consigne` (fait le 16 décembre, pas encore en ligne) — origine : BRIEF-REGLE
- [ ] [S] Charger le taux euro-dollar quotidien pour le budget en euros — origine : Fripon, 16 décembre
- [ ] [XS] Mettre à jour PITCH.md : courbe du budget sans frais, frais en option — origine : Fripon, 16 décembre
- [ ] [XS] Fixture de `tests/test_paris.py` : remplacer aussi l'attribut `app.regle` — origine : agent de la règle
- [ ] [S] Plan de design (couleurs, polices, mise en page) et écran de référence
- [ ] [S] Écran du jour : valeur pariée BTC/ETH, note d'hier, paris gagnés, consigne sur le budget fictif — origine : pitch
- [ ] [S] Tâche quotidienne `uv run bulletin jour` : prix du jour et pari du jour (fait, attend `app/regle.py`) ; la note se calcule à l'affichage — origine : pitch
- [ ] [S] Consigne quotidienne et budget fictif dans la tâche, une fois la règle de consigne choisie — origine : pitch
- [ ] [S] Courbe du budget fictif face à « acheter au départ et garder » — origine : pitch
- [ ] [XS] Mettre en ligne sur bulletin.ebgn.fr — origine : pitch

## Améliorations


## Pistes long terme
